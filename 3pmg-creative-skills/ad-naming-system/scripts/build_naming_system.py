#!/usr/bin/env python3
"""
Ad Naming System — workbook generator (brand-agnostic).

Builds a 4-tab .xlsx: Convention, Name Builder, Catalog, Taxonomy.
- Filename auto-builds with TEXTJOIN (skips blanks).
- Style is a dependent dropdown driven by Format (INDIRECT).
- Geo / Creator / Angle accept write-ins.
- Catalog is one row per hook variant; hook TYPE is a column, not in the name.

Usage:
  python build_naming_system.py --brand "Acme" --out ./out/
  python build_naming_system.py --config brand.json --out ./out/

Config JSON (all keys optional except brand) — see references/taxonomy.md.
"""
import argparse, json, os, re
import openpyxl
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ---------------- defaults ----------------
DEF = {
 "langs": ["EN", "SP", "ES"],
 "styles": {
   "VIDEO": ["UGC","Testimonial","Commercial","BrandHero","HowTo","Explainer","Illustrated","AIGen",
             "EDU","ExampleSession","Mashup","Yapper","MotionGfx","StockVideo","GreenScreen","Founder",
             "Screencast","NativeUI-Chat","NativeUI-Search","BoldPoster","BenefitsCard","EligibilityCard"],
   "STATIC": ["QuoteCard","PhotoCard","TypographicCard","Comparison","NativeUI-Chat","NativeUI-Search",
              "BoldPoster","EligibilityCard","BenefitsCard","SplitLayout","FullBleed","Testimonial",
              "WaitlistCard","HonestCard","SummerCard","StatCard","CarouselFrame"],
   "CAROUSEL": ["Testimonial","ShowDontTell","WaitlistDisruptor","Summer4Reasons","Comparison",
                "BenefitsCycle","HowItWorks","MythVsFact"],
   "GIF": ["MotionGfx","NativeUI","BoldPoster","StatLoop"],
   "CATALOG": ["DynamicProduct","Carousel","Collection","Overlay","LifestyleFrame",
               "GridCollection","InstantStorefront","CatalogUGC"],
 },
 "creators": ["StockLib","AIGen","Designer","Founder"],
 "angles": ["Awareness","Consideration","Conversion","SocialProof","Transformation","Authority",
            "Value","Urgency","Launch","BrandStory","Comparison","Objection"],
 "hooks": ["Question","Stat","PatternInterrupt","DirectCallout","Confession","Authority","Curiosity",
           "ProblemAgitation","Announcement","SocialProof","Contrarian","BoldClaim","RelatableScenario",
           "MythBust","Command","Reassurance"],
 "geos": ["ALL","US","INTL"],
 "ratios": ["9x16","1x1","4x5","16x9"],
 "statuses": ["Example","Active","Deployed","Ready to Deploy","In Production","Paused","Archived","Draft"],
 "examples": [
   {"Concept":"Example UGC","Status":"Example","Format":"VIDEO","Lang":"EN","Style":"UGC","Creator":"Designer",
    "Angle":"SocialProof","Hook":"Confession","Month":"Jan26","ID":"UGC001-1","Geo":"ALL","Ratio":"9x16",
    "Campaign":"Prospecting","Hook Copy":"I almost didn't try this. Here's what changed my mind."},
   {"Concept":"Example Quote Card","Status":"Example","Format":"STATIC","Lang":"EN","Style":"QuoteCard","Creator":"Designer",
    "Angle":"SocialProof","Hook":"SocialProof","Month":"Jan26","ID":"TES001","Geo":"ALL","Ratio":"1x1",
    "Campaign":"Prospecting","Hook Copy":"Best purchase I've made all year. - verified buyer"},
 ],
}
FORMATS = ["VIDEO","STATIC","CAROUSEL","GIF","CATALOG"]
MONTHS = [m+y for y in ["26","27"] for m in ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]]
# filename segment order (identity first, render attrs last; hook is NOT here)
ORDER = ["Format","Lang","Style","Creator","Angle","Month","ID","Geo","Ratio"]
NB_ORDER = ORDER  # Name Builder mirrors the filename segments
CATCOLS = ["Concept","Status","Format","Lang","Style","Creator","Angle","Hook","Month","ID","Geo","Ratio",
           "Filename (auto)","Campaign","Spend $ (MCP)","Hook Copy","Full Body Script","Script link","Asset link"]
WRITEIN = {"Geo","Creator","Angle"}

# ---------------- styling ----------------
INK="14172A";COBALT="2340E0";SLATE="606780";GOLD="B8860B";STRONG="2E9E6B"
def F(s=11,b=False,c="14172A"): return Font(name="Arial",size=s,bold=b,color=c)
def MONO(s=10,b=False,c=INK): return Font(name="Consolas",size=s,bold=b,color=c)
fill=lambda c:PatternFill("solid",fgColor=c)
thin=Side(style="thin",color="D5D9E2");BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
CTR=Alignment(horizontal="center",vertical="center",wrap_text=True)
LFT=Alignment(horizontal="left",vertical="center",wrap_text=True)
YEL=fill("FFF4E1");EXF=fill("EAF2FF");DEPF=fill("EAFBF1")

def merge(cfg):
    c = dict(DEF); c.update({k:v for k,v in cfg.items() if k!="styles"})
    st = dict(DEF["styles"]); st.update(cfg.get("styles",{})); c["styles"]=st
    c["brand"]=cfg.get("brand","Brand")
    c["months"]=cfg.get("months",MONTHS)
    return c

def build(cfg, outdir):
    c = merge(cfg)
    wb = openpyxl.Workbook()
    rng = {}

    # ===== TAXONOMY =====
    tax = wb.active; tax.title="Taxonomy"
    tax["A1"]=("TAXONOMY — Style is split by Format (green). Extend any list by adding rows beneath it. "
               "Geo / Creator / Angle also accept write-ins.")
    tax["A1"].font=F(10,True,SLATE); tax.merge_cells("A1:R1"); tax.row_dimensions[1].height=28
    def putcol(col,name,vals,green=False):
        L=get_column_letter(col)
        h=tax.cell(row=2,column=col,value=name); h.font=F(11,True,"FFFFFF")
        h.fill=fill(STRONG if green else INK); h.alignment=CTR; h.border=BOX
        for i,v in enumerate(vals):
            cc=tax.cell(row=3+i,column=col,value=v); cc.font=F(10); cc.border=BOX; cc.alignment=LFT
        tax.column_dimensions[L].width=16
        return f"Taxonomy!${L}$3:${L}${2+len(vals)}"
    rng["Format"]=putcol(1,"Format",FORMATS)
    rng["Lang"]=putcol(2,"Lang",c["langs"])
    rng["VIDEO"]=putcol(3,"VIDEO styles",c["styles"]["VIDEO"],green=True)
    rng["STATIC"]=putcol(4,"STATIC styles",c["styles"]["STATIC"],green=True)
    rng["CAROUSEL"]=putcol(5,"CAROUSEL styles",c["styles"]["CAROUSEL"],green=True)
    rng["GIF"]=putcol(6,"GIF styles",c["styles"]["GIF"],green=True)
    rng["CATALOG"]=putcol(7,"CATALOG styles",c["styles"]["CATALOG"],green=True)
    rng["Creator"]=putcol(8,"Creator",c["creators"])
    rng["Angle"]=putcol(9,"Angle",c["angles"])
    rng["Hook"]=putcol(10,"Hook",c["hooks"])
    rng["Geo"]=putcol(11,"Geo",c["geos"])
    rng["Ratio"]=putcol(12,"Ratio",c["ratios"])
    rng["Month"]=putcol(13,"Month",c["months"])
    rng["Status"]=putcol(14,"Status",c["statuses"])
    for fmt in FORMATS:
        wb.defined_names.add(DefinedName(name=fmt, attr_text=rng[fmt]))
    tax.freeze_panes="A3"

    def simple_dv(field, writein=False):
        d=DataValidation(type="list", formula1=rng[field], allow_blank=True)
        if writein: d.showErrorMessage=False
        else:
            d.errorTitle="Not in taxonomy"; d.error="Pick from the list or add it on the Taxonomy tab."
        return d
    def style_dv(fmt_col_letter, first_row):
        d=DataValidation(type="list", formula1=f"INDIRECT(${fmt_col_letter}{first_row})", allow_blank=True)
        d.showErrorMessage=False
        d.promptTitle="Style"; d.prompt="Pick Format first — this list changes to match it."
        return d

    # ===== CONVENTION =====
    cv=wb.create_sheet("Convention"); cv.sheet_view.showGridLines=False
    for col,w in [("A",3),("B",21),("C",44),("D",30)]: cv.column_dimensions[col].width=w
    cv["B2"]=f"{c['brand']} — Ad Naming Convention"; cv["B2"].font=F(20,True,INK)
    cv["B3"]=("One name carries the identity layers; the analytical layers (Hook type, scripts) live as "
              "Catalog columns. Hand the Catalog to a diversity scorer to grade a campaign.")
    cv["B3"].font=F(10,False,SLATE); cv.merge_cells("B3:D3"); cv.row_dimensions[3].height=30
    cv["B5"]="THE NAME"; cv["B5"].font=F(11,True,COBALT)
    cv["B6"]="Format_Lang_Style_Creator_Angle_Month_ID_Geo_Ratio"; cv["B6"].font=MONO(12,True); cv.merge_cells("B6:D6")
    cv["B7"]="VIDEO_EN_UGC_Winnie_Searching_Jul26_UGC210-2_HOU_9x16"; cv["B7"].font=MONO(10,c=SLATE); cv.merge_cells("B7:D7")
    cv["B9"]="THREE THINGS TO KNOW"; cv["B9"].font=F(11,True,GOLD)
    notes=[
     "Hook is NOT in the filename. You keep a row per hook variant, so hook type is a Catalog column. That keeps every variant of one ad sharing an identical name except the variant number, so they stay side by side in the folder.",
     "Geo and Ratio sit last. Render attributes go at the end so a concept's size and market cuts group together. Geo is a free write-in (use short market codes).",
     "Style depends on Format. Pick VIDEO and you get video styles; pick STATIC and you get static styles. Set Format first, then Style.",
    ]
    for i,t in enumerate(notes):
        cv.cell(row=10+i,column=2,value="• "+t).font=F(9.5)
        cv.merge_cells(start_row=10+i,start_column=2,end_row=10+i,end_column=4); cv.row_dimensions[10+i].height=44
    r=14
    for j,h in enumerate(["Segment","What it is","In the filename?"]):
        cc=cv.cell(row=r,column=2+j,value=h); cc.font=F(10,True,"FFFFFF"); cc.fill=fill(INK); cc.alignment=LFT; cc.border=BOX
    segrows=[("Format","VIDEO / STATIC / CAROUSEL / GIF / CATALOG","Yes"),("Lang","/".join(c["langs"]),"Yes"),
     ("Style","Depends on Format — deep list each","Yes"),("Creator","Person or source (write-in ok)","Yes"),
     ("Angle","The argument (write-in ok)","Yes"),("Month","MonYY (Jul26)","Yes"),
     ("ID","Code + variant (UGC210-2)","Yes — variant here"),("Geo","Market code (write-in)","Yes — near end"),
     ("Ratio","9x16 / 1x1 / 4x5 / 16x9","Yes — last"),("Hook type","16 mechanics","No — Catalog column")]
    for i,(a,b,cc2) in enumerate(segrows):
        rr=r+1+i
        cv.cell(row=rr,column=2,value=a).font=F(10,True,COBALT)
        cv.cell(row=rr,column=3,value=b).font=F(9.5)
        cv.cell(row=rr,column=4,value=cc2).font=F(9.5,c=SLATE)
        for k in range(2,5): cv.cell(row=rr,column=k).border=BOX; cv.cell(row=rr,column=k).alignment=LFT
        cv.row_dimensions[rr].height=24

    # ===== NAME BUILDER =====
    nb=wb.create_sheet("Name Builder"); nb.sheet_view.showGridLines=False
    nb["B2"]="Name Builder"; nb["B2"].font=F(18,True,INK)
    nb["B3"]=("Pick Format first (Style depends on it). Built Filename joins with TEXTJOIN and skips blanks. "
              "ID holds the variant (UGC210-2). Yellow = fill in; green = depends on Format.")
    nb["B3"].font=F(9.5,False,SLATE); nb.merge_cells("B3:L3"); nb.row_dimensions[3].height=28
    sc=2; hr=5
    for j,h in enumerate(NB_ORDER+["Built Filename"]):
        cc=nb.cell(row=hr,column=sc+j,value=h); cc.font=F(10,True,"FFFFFF")
        cc.fill=fill(COBALT if h=="Built Filename" else INK); cc.alignment=CTR; cc.border=BOX
    nbcol={n:get_column_letter(sc+i) for i,n in enumerate(NB_ORDER)}
    FIRST=hr+1; N=22
    nbdvs={}
    for n in NB_ORDER:
        if n in ("Style","ID"): continue
        d=simple_dv(n, writein=(n in WRITEIN)); nb.add_data_validation(d); nbdvs[n]=d
    nbstyle=style_dv(nbcol["Format"], FIRST); nb.add_data_validation(nbstyle)
    for row in range(FIRST, FIRST+N):
        for i,n in enumerate(NB_ORDER):
            cell=nb.cell(row=row,column=sc+i); cell.border=BOX; cell.alignment=CTR; cell.font=F(10)
            cell.fill=DEPF if n=="Style" else YEL
            if n=="Style": nbstyle.add(cell)
            elif n in nbdvs: nbdvs[n].add(cell)
        refs=",".join(f"{nbcol[n]}{row}" for n in NB_ORDER)
        fcell=nb.cell(row=row,column=sc+len(NB_ORDER)); fcell.value=f'=_xlfn.TEXTJOIN("_",TRUE,{refs})'
        fcell.font=MONO(10); fcell.border=BOX; fcell.alignment=LFT
    ex=["VIDEO","EN",c["styles"]["VIDEO"][0],(c["creators"][0] if c["creators"] else "Designer"),
        (c["angles"][0] if c["angles"] else "Awareness"),"Jul26","UGC210-2",(c["geos"][0] if c["geos"] else "ALL"),"9x16"]
    for i,v in enumerate(ex): nb.cell(row=FIRST,column=sc+i,value=v)
    for i,n in enumerate(NB_ORDER): nb.column_dimensions[get_column_letter(sc+i)].width=12
    nb.column_dimensions[get_column_letter(sc+len(NB_ORDER))].width=54
    nb.freeze_panes=f"B{FIRST}"

    # ===== CATALOG =====
    cat=wb.create_sheet("Catalog"); cat.sheet_view.showGridLines=False
    cat["A1"]=("Catalog — one row per hook variant. Hook type is the analytical column. Spend stays blank; "
               "it joins later from the ad platform. Rows marked 'Example' are illustrative — replace them.")
    cat["A1"].font=F(10,True,SLATE); cat.merge_cells("A1:S1"); cat.row_dimensions[1].height=30
    hr=3
    for j,h in enumerate(CATCOLS):
        cc=cat.cell(row=hr,column=1+j,value=h); cc.font=F(10,True,"FFFFFF")
        cc.fill=fill(COBALT if h=="Filename (auto)" else INK); cc.alignment=CTR; cc.border=BOX
    catL={h:get_column_letter(1+i) for i,h in enumerate(CATCOLS)}
    ccn ={h:1+i for i,h in enumerate(CATCOLS)}
    CF=hr+1; CN=220
    catdvs={}
    for n in ["Status","Format","Lang","Creator","Angle","Hook","Month","Geo","Ratio"]:
        d=simple_dv(n, writein=(n in WRITEIN)); cat.add_data_validation(d); catdvs[n]=d
    catstyle=style_dv(catL["Format"], CF); cat.add_data_validation(catstyle)
    seg=ORDER
    for row in range(CF, CF+CN):
        for n in ["Status","Format","Lang","Style","Creator","Angle","Hook","Month","Geo","Ratio"]:
            cell=cat.cell(row=row,column=ccn[n]); cell.border=BOX; cell.alignment=CTR; cell.font=F(10)
            if n=="Style": catstyle.add(cell); cell.fill=DEPF
            elif n in catdvs: catdvs[n].add(cell)
        for n in ["Concept","ID","Campaign","Spend $ (MCP)","Hook Copy","Full Body Script","Script link","Asset link"]:
            cell=cat.cell(row=row,column=ccn[n]); cell.border=BOX; cell.font=F(9.5); cell.alignment=LFT
        refs=",".join(f"{catL[n]}{row}" for n in seg)
        fn=cat.cell(row=row,column=ccn["Filename (auto)"]); fn.value=f'=_xlfn.TEXTJOIN("_",TRUE,{refs})'
        fn.font=MONO(9); fn.border=BOX; fn.alignment=LFT
    cat.column_dimensions[catL["Concept"]].width=22
    cat.column_dimensions[catL["Status"]].width=13
    for n in seg: cat.column_dimensions[catL[n]].width=12
    cat.column_dimensions[catL["Hook"]].width=15
    cat.column_dimensions[catL["Filename (auto)"]].width=46
    cat.column_dimensions[catL["Campaign"]].width=14
    cat.column_dimensions[catL["Spend $ (MCP)"]].width=13
    for n in ["Hook Copy","Full Body Script","Script link","Asset link"]:
        cat.column_dimensions[catL[n]].width=30
    cat.freeze_panes=f"C{CF}"

    for i,exrow in enumerate(c["examples"]):
        row=CF+i
        for k,v in exrow.items():
            if k in ccn: cat.cell(row=row,column=ccn[k],value=v)
        for j in range(1,len(CATCOLS)+1):
            cur=cat.cell(row=row,column=j)
            if CATCOLS[j-1] not in ("Filename (auto)","Style"):
                cur.fill=EXF

    wb._sheets.sort(key=lambda s:{"Convention":0,"Name Builder":1,"Catalog":2,"Taxonomy":3}.get(s.title,9))
    safe=re.sub(r"[^A-Za-z0-9]+","_",c["brand"]).strip("_") or "Brand"
    os.makedirs(outdir, exist_ok=True)
    path=os.path.join(outdir, f"{safe}_Ad_Naming_System.xlsx")
    wb.save(path)
    return path

def verify(path):
    wb=openpyxl.load_workbook(path)
    names=[d for d in wb.defined_names]
    dep=[dv.formula1 for dv in wb["Catalog"].data_validations.dataValidation if "INDIRECT" in (dv.formula1 or "")]
    print(f"named ranges: {names}")
    print(f"dependent style DV: {dep[:1]}")
    print(f"saved: {path}")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--config", help="path to brand JSON config")
    ap.add_argument("--brand", help="brand name (if no config)")
    ap.add_argument("--out", default=".", help="output directory")
    a=ap.parse_args()
    cfg={}
    if a.config:
        cfg=json.load(open(a.config))
    if a.brand:
        cfg["brand"]=a.brand
    if not cfg.get("brand"):
        cfg["brand"]="Brand"
    path=build(cfg, a.out)
    verify(path)

if __name__=="__main__":
    main()
