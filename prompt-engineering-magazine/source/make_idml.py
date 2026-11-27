# -*- coding: utf-8 -*-
"""Build an IDML: per page, a placed text-less PDF artwork (with bleed) + native RTL text frames."""
import json, os, re, zipfile, html
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(__file__), "out")
PX = 0.75                       # css px -> pt
PW, PH = 595.2755905511812, 841.8897637795276
BL = 8.503937007874017          # 3 mm
HALF = PH / 2
runs = json.load(open(os.path.join(OUT, "textruns.json")))

FAM = {"cairo": "Cairo", "plex": "IBM Plex Sans Arabic", "mono": "JetBrains Mono"}
STY = {"Cairo": {400: "Regular", 600: "SemiBold", 700: "Bold", 800: "ExtraBold", 900: "Black"},
       "IBM Plex Sans Arabic": {300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "Bold", 900: "Bold"},
       "JetBrains Mono": {400: "Regular", 500: "Regular", 600: "Bold", 700: "Bold", 800: "Bold", 900: "Bold"}}
colors = {}

def font(fam, w):
    f = FAM.get(fam.split(",")[0].strip().strip('"').lower(), "IBM Plex Sans Arabic")
    w = int(float(w)); m = STY[f]
    k = min(m, key=lambda x: abs(x - w))
    return f, m[k]

def color(c):
    m = re.findall(r"[\d.]+", c)
    r, g, b = [int(float(x)) for x in m[:3]]
    a = float(m[3]) if len(m) > 3 else 1
    if a < .05: return None
    name = "c%02X%02X%02X" % (r, g, b)
    colors[name] = (r, g, b)
    return "Color/" + name

def x_(s):
    return escape(s).replace('"', "&quot;")

def geo(x1, y1, x2, y2):
    pts = [(x1, y1), (x1, y2), (x2, y2), (x2, y1)]
    return ('<Properties><PathGeometry><GeometryPathType PathOpen="false"><PathPointArray>%s</PathPointArray></GeometryPathType></PathGeometry></Properties>' %
            "".join('<PathPointType Anchor="%.3f %.3f" LeftDirection="%.3f %.3f" RightDirection="%.3f %.3f"/>' % (x, y, x, y, x, y) for x, y in pts))

stories, spreads = [], []
sid = 0
for pi, pg in enumerate(runs):
    items = []
    # artwork
    x1, y1, x2, y2 = -BL, -HALF - BL, PW + BL, HALF + BL
    items.append('<Rectangle Self="art%d" ItemLayer="uLart" ContentType="GraphicType" StrokeWeight="0" FillColor="Swatch/None" StrokeColor="Swatch/None" ItemTransform="1 0 0 1 0 0" Locked="true">%s'
                 '<PDF Self="pdf%d" ItemTransform="1 0 0 1 %.3f %.3f"><Properties><GraphicBounds Left="0" Top="0" Right="%.3f" Bottom="%.3f"/></Properties>'
                 '<PDFAttribute PageNumber="%d" PDFCrop="CropMedia" TransparentBackground="true"/>'
                 '<Link Self="lnk%d" AssetURL="$ID/" AssetID="$ID/" LinkResourceURI="file:book_art.pdf" LinkResourceFormat="$ID/Adobe Portable Document Format (PDF)" StoredState="Normal" LinkClassID="35906" LinkClientID="257" LinkResourceModified="false" LinkObjectModified="false" ShowInUI="true" CanEmbed="true" CanUnembed="true" CanPackage="true" ImportPolicy="NoAutoImport" ExportPolicy="NoAutoExport" LinkImportStamp="" LinkImportModificationTime="" LinkImportTime=""/></PDF></Rectangle>' % (
                     pi, geo(x1, y1, x2, y2), pi, x1, y1, PW + 2 * BL, PH + 2 * BL, pi + 1, pi))
    for fr in pg["frames"]:
        sid += 1
        x = fr["x"] * PX; y = fr["y"] * PX; w = fr["w"] * PX; h = fr["h"] * PX
        al = fr["align"]
        rtl = fr["dir"] == "rtl"
        # grow frame to absorb reflow differences (extend toward the line start side)
        ext = 6.0
        if al in ("start", "right", "justify") and rtl:
            fx1, fx2 = x - ext, x + w + 1
        elif al == "center":
            fx1, fx2 = x - ext / 2, x + w + ext / 2
        else:
            fx1, fx2 = x - 1, x + w + ext
        fy1, fy2 = y - 1, y + h * 1.3 + 6
        just = {"start": "RightAlign" if rtl else "LeftAlign", "right": "RightAlign", "left": "LeftAlign", "center": "CenterAlign",
                "justify": "RightJustified" if rtl else "LeftJustified", "end": "LeftAlign" if rtl else "RightAlign"}.get(al, "RightAlign")
        csr = []
        first = True
        for r in fr["runs"]:
            if r.get("br"):
                csr.append('<CharacterStyleRange AppliedCharacterStyle="CharacterStyle/$ID/[No character style]"><Content>&#x2028;</Content></CharacterStyleRange>')
                continue
            tx = r["t"]
            if first: tx = tx.lstrip(); first = False
            if not tx: continue
            f, st = font(r["fam"], r["w"])
            col = color(r["col"]) or "Swatch/None"
            lh = r["lh"]
            lead = float(lh[:-2]) * PX if lh.endswith("px") else r["sz"] * PX * 1.3
            csr.append('<CharacterStyleRange AppliedCharacterStyle="CharacterStyle/$ID/[No character style]" FontStyle="%s" PointSize="%.2f" FillColor="%s" CharacterDirection="DefaultDirection" DigitsType="DefaultDigits">'
                       '<Properties><AppliedFont type="string">%s</AppliedFont><Leading type="unit">%.2f</Leading></Properties><Content>%s</Content></CharacterStyleRange>' % (
                           st, r["sz"] * PX, col, f, lead, x_(tx.rstrip() if r is fr["runs"][-1] else tx)))
        if not csr:
            sid -= 1; continue
        u = "u%d" % sid
        stories.append((u, '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<idPkg:Story xmlns:idPkg="http://ns.adobe.com/AdobeInDesign/idml/1.0/packaging" DOMVersion="16.0">'
                           '<Story Self="%s" AppliedTOCStyle="n" TrackChanges="false" StoryTitle="$ID/" AppliedNamedGrid="n">'
                           '<StoryPreference OpticalMarginAlignment="false" OpticalMarginSize="12" FrameType="TextFrameType" StoryOrientation="Horizontal" StoryDirection="%s"/>'
                           '<ParagraphStyleRange AppliedParagraphStyle="ParagraphStyle/ArabicText" Justification="%s" ParagraphDirection="%s">%s</ParagraphStyleRange></Story></idPkg:Story>' % (
                               u, "RightToLeftDirection" if rtl else "LeftToRightDirection", just, "RightToLeftDirection" if rtl else "LeftToRightDirection", "".join(csr))))
        items.append('<TextFrame Self="tf%d" ParentStory="%s" PreviousTextFrame="n" NextTextFrame="n" ContentType="TextType" ItemLayer="uLtext" FillColor="Swatch/None" StrokeColor="Swatch/None" StrokeWeight="0" ItemTransform="1 0 0 1 0 0">%s'
                     '<TextFramePreference TextColumnCount="1" AutoSizingType="Off" VerticalJustification="TopAlign" FirstBaselineOffset="AscentOffset" UseNoLineBreaksForAutoSizing="false" IgnoreWrap="true"><Properties><InsetSpacing type="list"><ListItem type="unit">0</ListItem><ListItem type="unit">0</ListItem><ListItem type="unit">0</ListItem><ListItem type="unit">0</ListItem></InsetSpacing></Properties></TextFramePreference></TextFrame>' % (
                         sid, u, geo(fx1, fy1 - HALF, fx2, fy2 - HALF)))
    spreads.append('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<idPkg:Spread xmlns:idPkg="http://ns.adobe.com/AdobeInDesign/idml/1.0/packaging" DOMVersion="16.0">'
                   '<Spread Self="sp%d" PageCount="1" BindingLocation="0" AllowPageShuffle="true" ItemTransform="1 0 0 1 0 0" ShowMasterItems="true" PageTransitionType="None" FlattenerOverride="Default">'
                   '<Page Self="pg%d" Name="%d" AppliedMaster="uMA" OverrideList="" TabOrder="" GridStartingPoint="TopOutside" UseMasterGrid="true" MasterPageTransform="1 0 0 1 0 0" '
                   'GeometricBounds="0 0 %.6f %.6f" ItemTransform="1 0 0 1 0 %.6f"><Properties><PageColor type="enumeration">UseMasterColor</PageColor></Properties>'
                   '<MarginPreference ColumnCount="1" ColumnGutter="12" Top="56.69" Bottom="51.02" Left="45.35" Right="45.35" ColumnDirection="Horizontal" ColumnsPositions="0 504.57"/></Page>%s</Spread></idPkg:Spread>' % (
                       pi, pi, pi + 1, PH, PW, -HALF, "".join(items)))

NS = 'xmlns:idPkg="http://ns.adobe.com/AdobeInDesign/idml/1.0/packaging" DOMVersion="16.0"'
HDR = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
colxml = "".join('<Color Self="Color/%s" Model="Process" Space="RGB" ColorValue="%d %d %d" ColorOverride="Normal" AlternateSpace="NoAlternateColor" AlternateColorValue="" Name="%s" ColorEditable="true" ColorRemovable="true" Visible="true" SwatchCreatorID="7937"/>' % (n, r, g, b, n) for n, (r, g, b) in sorted(colors.items()))
graphic = (HDR + '<idPkg:Graphic %s>'
           '<Color Self="Color/Black" Model="Process" Space="CMYK" ColorValue="0 0 0 100" ColorOverride="Specialblack" AlternateSpace="NoAlternateColor" AlternateColorValue="" Name="Black" ColorEditable="false" ColorRemovable="false" Visible="true" SwatchCreatorID="7937"/>'
           '<Color Self="Color/Paper" Model="Process" Space="CMYK" ColorValue="0 0 0 0" ColorOverride="Specialpaper" AlternateSpace="NoAlternateColor" AlternateColorValue="" Name="Paper" ColorEditable="true" ColorRemovable="false" Visible="true" SwatchCreatorID="7937"/>'
           '<Color Self="Color/Registration" Model="Registration" Space="CMYK" ColorValue="100 100 100 100" ColorOverride="Specialregistration" AlternateSpace="NoAlternateColor" AlternateColorValue="" Name="Registration" ColorEditable="false" ColorRemovable="false" Visible="true" SwatchCreatorID="7937"/>'
           '%s'
           '<Swatch Self="Swatch/None" Name="None" ColorEditable="false" ColorRemovable="false" Visible="true" SwatchCreatorID="7937"/>'
           '<StrokeStyle Self="StrokeStyle/$ID/Solid" Name="$ID/Solid"/></idPkg:Graphic>') % (NS, colxml)
styles = (HDR + '<idPkg:Styles %s>'
          '<RootCharacterStyleGroup Self="u79"><CharacterStyle Self="CharacterStyle/$ID/[No character style]" Imported="false" Name="$ID/[No character style]"/></RootCharacterStyleGroup>'
          '<RootParagraphStyleGroup Self="u78"><ParagraphStyle Self="ParagraphStyle/$ID/[No paragraph style]" Name="$ID/[No paragraph style]" Imported="false"/>'
          '<ParagraphStyle Self="ParagraphStyle/$ID/NormalParagraphStyle" Name="$ID/NormalParagraphStyle" Imported="false" NextStyle="ParagraphStyle/$ID/NormalParagraphStyle"><Properties><BasedOn type="object">ParagraphStyle/$ID/[No paragraph style]</BasedOn></Properties></ParagraphStyle>'
          '<ParagraphStyle Self="ParagraphStyle/ArabicText" Name="ArabicText" Imported="false" NextStyle="ParagraphStyle/ArabicText" ParagraphDirection="RightToLeftDirection" Composer="$ID/HL Composer Optyca" Hyphenation="false" PointSize="10" FillColor="Color/c120E2A">'
          '<Properties><BasedOn type="object">ParagraphStyle/$ID/NormalParagraphStyle</BasedOn><AppliedFont type="string">IBM Plex Sans Arabic</AppliedFont><AppliedLanguage type="object">$ID/Arabic</AppliedLanguage></Properties></ParagraphStyle></RootParagraphStyleGroup>'
          '<RootCellStyleGroup Self="u8b"><CellStyle Self="CellStyle/$ID/[None]" Name="$ID/[None]"/></RootCellStyleGroup>'
          '<RootTableStyleGroup Self="u8d"><TableStyle Self="TableStyle/$ID/[No table style]" Name="$ID/[No table style]"/></RootTableStyleGroup>'
          '<RootObjectStyleGroup Self="u97"><ObjectStyle Self="ObjectStyle/$ID/[None]" Name="$ID/[None]"/>'
          '<ObjectStyle Self="ObjectStyle/$ID/[Normal Graphics Frame]" Name="$ID/[Normal Graphics Frame]"><Properties><BasedOn type="object">ObjectStyle/$ID/[None]</BasedOn></Properties></ObjectStyle>'
          '<ObjectStyle Self="ObjectStyle/$ID/[Normal Text Frame]" Name="$ID/[Normal Text Frame]"><Properties><BasedOn type="object">ObjectStyle/$ID/[None]</BasedOn></Properties></ObjectStyle></RootObjectStyleGroup>'
          '</idPkg:Styles>') % NS
prefs = (HDR + '<idPkg:Preferences %s>'
         '<DocumentPreference PageHeight="%.6f" PageWidth="%.6f" PagesPerDocument="%d" FacingPages="false" DocumentBleedTopOffset="%.6f" DocumentBleedBottomOffset="%.6f" DocumentBleedInsideOrLeftOffset="%.6f" DocumentBleedOutsideOrRightOffset="%.6f" DocumentBleedUniformSize="true" PageBinding="RightToLeft" ColumnDirection="Horizontal" Intent="PrintIntent" AllowPageShuffle="true"/>'
         '<MarginPreference ColumnCount="1" ColumnGutter="12" Top="56.69" Bottom="51.02" Left="45.35" Right="45.35" ColumnDirection="Horizontal" ColumnsPositions="0 504.57"/>'
         '<ViewPreference HorizontalMeasurementUnits="Millimeters" VerticalMeasurementUnits="Millimeters"/>'
         '</idPkg:Preferences>') % (NS, PH, PW, len(spreads), BL, BL, BL, BL)
master = (HDR + '<idPkg:MasterSpread %s><MasterSpread Self="uMA" Name="A-Master" NamePrefix="A" BaseName="Master" ShowMasterItems="true" PageCount="1" OverriddenPageItemProps="" PrimaryTextFrame="n" ItemTransform="1 0 0 1 0 0">'
          '<Page Self="uMAp" Name="A" GeometricBounds="0 0 %.6f %.6f" ItemTransform="1 0 0 1 0 %.6f" OverrideList="" TabOrder="" GridStartingPoint="TopOutside" UseMasterGrid="true" MasterPageTransform="1 0 0 1 0 0">'
          '<Properties><PageColor type="enumeration">UseMasterColor</PageColor></Properties><MarginPreference ColumnCount="1" ColumnGutter="12" Top="56.69" Bottom="51.02" Left="45.35" Right="45.35" ColumnDirection="Horizontal" ColumnsPositions="0 504.57"/></Page></MasterSpread></idPkg:MasterSpread>') % (NS, PH, PW, -HALF)
fonts = HDR + '<idPkg:Fonts %s/>' % NS
backing = HDR + '<idPkg:BackingStory %s><XmlStory Self="ubs" AppliedTOCStyle="n" TrackChanges="false" StoryTitle="$ID/" AppliedNamedGrid="n"><ParagraphStyleRange AppliedParagraphStyle="ParagraphStyle/$ID/NormalParagraphStyle"><CharacterStyleRange AppliedCharacterStyle="CharacterStyle/$ID/[No character style]"/></ParagraphStyleRange></XmlStory></idPkg:BackingStory>' % NS
tags = HDR + '<idPkg:Tags %s><XMLTag Self="XMLTag/Root" Name="Root"><Properties><TagColor type="enumeration">LightBlue</TagColor></Properties></XMLTag></idPkg:Tags>' % NS
design = (HDR + '<?aid style="50" type="document" readerVersion="6.0" featureSet="257" product="16.0(32)" ?>\n'
          '<Document %s Self="d" StoryList="%s" Name="Prompt-Engineering-Magazine" ZeroPoint="0 0" ActiveLayer="uLtext" CMYKProfile="Coated FOGRA39 (ISO 12647-2:2004)" RGBProfile="sRGB IEC61966-2.1" SolidColorIntent="UseColorSettings" AfterBlendingIntent="UseColorSettings" DefaultImageIntent="UseColorSettings" RGBPolicy="PreserveEmbeddedProfiles" CMYKPolicy="CombinationOfPreserveAndSafeCmyk" AccurateLABSpots="false">'
          '<Language Self="Language/$ID/Arabic" Name="$ID/Arabic" SingleQuotes="‘’" DoubleQuotes="“”" PrimaryLanguageName="$ID/Arabic" SublanguageName="$ID/" Id="65" HyphenationVendor="" SpellingVendor=""/>'
          '<idPkg:Graphic src="Resources/Graphic.xml"/><idPkg:Fonts src="Resources/Fonts.xml"/><idPkg:Styles src="Resources/Styles.xml"/>'
          '<idPkg:Preferences src="Resources/Preferences.xml"/><idPkg:Tags src="XML/Tags.xml"/>'
          '<Layer Self="uLart" Name="Artwork (locked)" Visible="true" Locked="true" IgnoreWrap="false" ShowGuides="true" LockGuides="false" UI="true" Expendable="true" Printable="true"><Properties><LayerColor type="enumeration">LightBlue</LayerColor></Properties></Layer>'
          '<Layer Self="uLtext" Name="Text (editable)" Visible="true" Locked="false" IgnoreWrap="false" ShowGuides="true" LockGuides="false" UI="true" Expendable="true" Printable="true"><Properties><LayerColor type="enumeration">Red</LayerColor></Properties></Layer>'
          '<idPkg:MasterSpread src="MasterSpreads/MasterSpread_uMA.xml"/>%s<idPkg:BackingStory src="XML/BackingStory.xml"/>%s</Document>') % (
    NS, " ".join(u for u, _ in stories),
    "".join('<idPkg:Spread src="Spreads/Spread_sp%d.xml"/>' % i for i in range(len(spreads))),
    "".join('<idPkg:Story src="Stories/Story_%s.xml"/>' % u for u, _ in stories))
container = HDR + '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="designmap.xml" media-type="text/xml"/></rootfiles></container>'

dst = os.path.join(OUT, "indesign", "Prompt-Engineering-Magazine.idml")
os.makedirs(os.path.dirname(dst), exist_ok=True)
with zipfile.ZipFile(dst, "w") as z:
    z.writestr(zipfile.ZipInfo("mimetype"), "application/vnd.adobe.indesign-idml-package", compress_type=zipfile.ZIP_STORED)
    def w(n, s): z.writestr(n, s.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
    w("META-INF/container.xml", container); w("designmap.xml", design)
    w("Resources/Graphic.xml", graphic); w("Resources/Fonts.xml", fonts); w("Resources/Styles.xml", styles); w("Resources/Preferences.xml", prefs)
    w("MasterSpreads/MasterSpread_uMA.xml", master); w("XML/BackingStory.xml", backing); w("XML/Tags.xml", tags)
    for i, s in enumerate(spreads): w("Spreads/Spread_sp%d.xml" % i, s)
    for u, s in stories: w("Stories/Story_%s.xml" % u, s)
print("idml", dst, "stories", len(stories), "colors", len(colors))
