# CAD & CONSTRUCTION DRAWING STANDARD
## Standard Operating Rules for Working Drawing & Detail Engineering Drawing (DED)

**Document Code:** ICS-ENG-CAD-STD-001  
**Revision:** 00  
**Status:** Proposed Internal Standard  
**Application:** Architectural, Structural, Civil, Mechanical, Electrical & Plumbing (MEP)  
**Unit:** Millimeter (mm), unless otherwise specified  
**Issue date:** December 2026

---

# 1. GENERAL DRAFTING PRINCIPLES

## 1.1 Drawing philosophy

Every construction drawing must satisfy these requirements:

1. **Accuracy:** geometry and dimensions represent the approved design.
2. **Clarity:** information is understandable without verbal explanation.
3. **Consistency:** identical objects use identical graphical conventions.
4. **Hierarchy:** important elements are visually distinguishable from secondary information.
5. **Completeness:** construction-critical information is not omitted.
6. **Coordination:** architectural, structural, civil, and MEP drawings are coordinated.
7. **Constructability:** details are practical and technically executable.
8. **Traceability:** every drawing has an identity, revision, date, and responsible personnel.

## 1.2 Drawing quality hierarchy

Maintain this visual hierarchy:

- **Primary:** elements being cut through or constructed.
- **Secondary:** elements behind, above, or below primary elements.
- **Tertiary:** dimensions, annotations, grids, reference lines, and symbols.
- **Supporting:** hatch patterns, furniture, background references, and explanatory graphics.

The drawing must communicate construction information before decorative or supporting graphics.

## 1.3 Fundamental rules

- Never rely on color alone to communicate technical information.
- Never assign lineweights randomly.
- Never use multiple text styles for the same annotation category.
- Never approximate dimensions when exact geometry is available.
- Never duplicate dimensions unnecessarily.
- Never allow dimension text, leaders, tags, or annotations to overlap.
- Never place critical information outside the printable area.
- Never issue drawings with unresolved design conflicts.
- Never scale model geometry to fit a drawing sheet.
- Never use unexplained abbreviations or symbols.

# 2. CAD DRAWING ENVIRONMENT & FILE SETUP

## 2.1 Units

| Parameter | Standard |
|---|---|
| Drawing unit | Millimeter |
| Insertion scale | Millimeters |
| General linear precision | 0 decimal places |
| Angular precision | 0.0° or as required |
| Model space | Full-size 1:1 |
| Paper space | Actual sheet size |
| Dimension measurement | Actual geometry |

Exceptions:

- Large site plans may use meters if explicitly declared.
- Survey coordinates must preserve their specified coordinate system and precision.
- Levels may use meters with three decimal places where required.
- Steel fabrication dimensions must follow the applicable fabrication specification.

**Mandatory:** Draw all building geometry at actual size in Model Space. Control print scale through viewport settings, not by resizing the model.

## 2.2 Coordinate system

- Use World Coordinate System (WCS) unless a documented local coordinate system is necessary.
- Maintain a consistent project origin.
- Establish project grids and reference points.
- Avoid arbitrary rotation of building geometry.
- Use named UCS configurations for rotated views where necessary without changing project coordinates.

## 2.3 Initial CAD settings

Recommended initial settings:

| Variable | Recommended value |
|---|---|
| INSUNITS | 4 (millimeters) |
| LUNITS | Decimal |
| LUPREC | 0 |
| ANGBASE | 0 |
| ANGDIR | 0 |
| UCS | World |
| PSLTSCALE | 1 |
| MSLTSCALE | 1 |
| LTSCALE | 1 initially; verify by plotting |

Also:

- Use OSNAP for accurate object selection.
- Use ORTHO for controlled horizontal and vertical drafting.
- Use POLAR tracking where appropriate.
- Use object properties rather than visual estimation.
- Maintain consistent annotation and dimension styles.

## 2.4 CAD file format

- Native working file: DWG.
- Exchange file: DXF when necessary.
- Issued drawing: PDF.
- Reference images: JPG/PNG.
- External references: XREF.

The issued DWG must not depend on undocumented external references or missing fonts.

# 3. DRAWING SHEET & PAPER STANDARD

Reference: ISO 5457.

## 3.1 Standard paper sizes

| Sheet | Width (mm) | Height (mm) |
|---|---:|---:|
| A0 | 1189 | 841 |
| A1 | 841 | 594 |
| A2 | 594 | 420 |
| A3 | 420 | 297 |
| A4 | 297 | 210 |

Landscape is the default for construction drawings. Portrait may be used for elevations, vertical details, schedules, and narrow compositions.

## 3.2 Sheet margins

Recommended office standard:

- Binding margin: 20 mm.
- Other margins: 10 mm.
- Title block: bottom-right corner.
- Keep all drawing content inside the printable frame.
- Do not place dimensions or annotations outside the drawing border.

## 3.3 Sheet selection

| Drawing type | Recommended sheet |
|---|---|
| Overall site plan | A1 / A0 |
| General floor plan | A1 / A2 |
| Structural framing plan | A1 / A2 |
| Building elevation | A1 / A2 |
| Building sections | A1 / A2 |
| Construction details | A3 / A2 |
| Small installation details | A4 / A3 |
| Schedules | A3 / A2 |

Select sheet size based on legibility, not simply to reduce the number of sheets.

## 3.4 Title block

Every issued sheet must include:

- Company name and logo.
- Project name and location.
- Client name.
- Drawing title and number.
- Discipline.
- Drawing scale and sheet size.
- Date of issue and revision.
- Drawn by, checked by, and approved by.
- Drawing status.
- Sheet number / total sheets.

Reference: ISO 7200:2004.

# 4. SCALE & VIEWPORT STANDARD

Reference: ISO 5455.

## 4.1 Preferred scales

| Drawing application | Preferred scale |
|---|---|
| Site plan | 1:500 / 1:200 |
| General arrangement plan | 1:100 |
| Architectural floor plan | 1:100 / 1:50 |
| Building elevation | 1:100 / 1:50 |
| Building section | 1:100 / 1:50 |
| Structural plan | 1:100 / 1:50 |
| Wall details | 1:20 / 1:10 |
| Staircase details | 1:20 / 1:10 |
| Toilet details | 1:20 / 1:10 |
| Waterproofing details | 1:10 / 1:5 |
| Connection details | 1:10 / 1:5 / 1:2 |
| Component details | 1:5 / 1:2 / 1:1 |

## 4.2 Scale rules

1. Keep all model geometry at 1:1.
2. Assign a defined scale to every viewport.
3. Use preferred standard scales; do not use arbitrary scales without justification.
4. State the scale on the drawing.
5. If multiple scales appear on one sheet, label each view individually.
6. Use NTS (Not To Scale) for schematic or non-geometric representations.
7. Written dimensions govern over measurements taken from a PDF, subject to the project document-control rules.

## 4.3 Detail enlargement

If a detail is too small to read at the parent drawing scale:

- Create a separate enlarged detail.
- Assign a detail reference.
- Indicate the detail location on the parent drawing.
- State the enlarged scale.
- Verify consistency between parent and enlarged drawings.

# 5. LINEWEIGHT STANDARD

Reference: ISO 128-2:2022.

A construction drawing must have a clear visual hierarchy. All lines must not appear equally thick.

## 5.1 Approved lineweight series

The ISO lineweight series includes:

**0.13 / 0.18 / 0.25 / 0.35 / 0.50 / 0.70 / 1.00 / 1.40 / 2.00 mm**, plus **0.00 mm** reserved for annotation (A3)

Use this reduced office palette:

| Lineweight | Application |
|---:|---|
| 0.13 mm | Very fine secondary information |
| 0.18 mm | Hatch, light furniture, background elements |
| 0.25 mm | Dimensions, annotations, grid, hidden lines |
| 0.35 mm | General object outlines, secondary elements |
| 0.50 mm | Primary building outlines, major structural elements |
| 0.70 mm | Main cut elements, heavy section profiles |
| 1.00 mm | Special emphasis only |

Avoid 1.40 mm and 2.00 mm for ordinary building drawings.

## 5.2 Lineweight by drawing element

| Drawing element | Plot lineweight |
|---|---:|
| Main cut wall | 0.50–0.70 mm |
| Main column cut | 0.50–0.70 mm |
| Main beam cut | 0.50–0.70 mm |
| Slab cut profile | 0.50 mm |
| Visible objects in elevation | 0.35 mm |
| Secondary visible objects | 0.25 mm |
| Furniture | 0.18–0.25 mm |
| Door/window details | 0.25–0.35 mm |
| Hidden elements | 0.25 mm |
| Centerline | 0.25 mm |
| Gridline | 0.25 mm |
| Dimension line | **0.00 mm** (A3) |
| Extension line | **0.00 mm** (A3) |
| Leader line | **0.00 mm** (A3) |
| Hatch | 0.13–0.18 mm |
| Text / annotation | **0.00 mm** (A3) |
| Drawing border | 0.50–0.70 mm |

## 5.3 Section hierarchy

1. Elements physically cut by the section plane are visually dominant.
2. Elements behind the section plane are thinner.
3. Background elements are thinner still.
4. Annotation and dimensions must not overpower building geometry.

The viewer should immediately distinguish cut elements, visible elements, and background elements.

## 5.4 CTB plotting

Use one standardized office CTB file. The following is an initial mapping, not permission to assign colors arbitrarily:

| Color index | Suggested lineweight |
|---|---:|
| 1 – Red | 0.18 mm |
| 2 – Yellow | 0.25 mm |
| 3 – Green | 0.35 mm |
| 4 – Cyan | 0.25 mm |
| 5 – Blue | 0.50 mm |
| 6 – Magenta | 0.35 mm |
| 7 – White/Black | 0.25 mm |
| 8 – Gray | 0.13 mm |
| 9 – Light gray | 0.18 mm |
| 250–255 | 0.13–0.25 mm |

- Use ByLayer for object color, linetype, and lineweight wherever practical.
- Coordinate CTB mapping with the approved layer table.
- Test the CTB on representative sheets.
- Do not mix CTB and STB systems within a project without an approved conversion procedure.

# 6. LINETYPE STANDARD

## 6.1 Approved line types

| Line type | Application |
|---|---|
| Continuous | Visible edges and object outlines |
| Hidden / Dashed | Hidden or concealed objects |
| Center | Centerlines and axes |
| Dash Dot | Special reference or centerline |
| Phantom | Alternate positions or overhead references |
| Dotted | Temporary or specific reference information |

## 6.2 Application rules

- Use continuous lines for visible edges.
- Use dashed lines for concealed objects.
- Use centerlines for axes and centers of circular or symmetrical elements.
- Make gridlines distinguishable from building outlines.
- Identify overhead elements using an agreed convention.
- Ensure different line types remain distinguishable after printing.

## 6.3 Linetype scale

- Test linetype appearance at actual plotting scale.
- Avoid dash patterns that print as continuous lines.
- Avoid patterns so long that lines appear disconnected.
- Use consistent global and object linetype scales.
- Check dashed and center lines in model and paper space.

# 7. LETTERING & TEXT STANDARD

Reference: ISO 3098-1:2015.

Text is a technical component, not decoration.

## 7.1 Approved fonts

Preferred fonts:

1. ISO-compliant technical lettering font.
2. Simple sans-serif technical fonts.
3. SHX fonts compatible with the office CAD environment.

Recommended office choices: ISOCP, ISOCT, or Arial where appropriate.

Avoid decorative, handwriting, excessively condensed, or unavailable fonts. Distribute or embed fonts where supported.

## 7.2 Printed text height

The following values are final paper heights, not arbitrary model-space heights:

| Text category | Printed height |
|---|---:|
| Main drawing title | 5.0 mm |
| View title | 3.5 mm |
| Section/detail title | 3.5 mm |
| Room name | 2.5–3.0 mm |
| General annotation | 2.5 mm |
| Dimension text | 2.5 mm |
| Level annotation | 2.5 mm |
| Material annotation | 2.5 mm |
| General notes | 2.5 mm |
| Supplementary note | 1.8 mm |
| Title block main text | 2.5 mm |
| Title block supplementary text | 1.8 mm |

**Minimum recommended printed text height: 1.8 mm.** Critical construction information must not be reduced merely to fit a crowded drawing.

## 7.3 Text height calculation

For non-annotative model-space text:

`H_model = H_paper × drawing scale denominator`

Examples:

- At 1:100, 2.5 mm paper text = 250 mm model text.
- At 1:50, 2.5 mm paper text = 125 mm model text.

For annotative text, use paper-space height and assign the correct annotation scales. Never multiply twice.

## 7.4 Text formatting

- Use consistent capitalization by annotation category.
- Do not mix fonts within one annotation block.
- Maintain consistent alignment.
- Avoid unnecessary underlining, bolding, and italics.
- Do not stretch text horizontally or vertically.
- Do not use excessive spaces to position text.
- Use appropriate MTEXT paragraph spacing.

# 8. DIMENSIONING STANDARD

Reference: ISO 129-1:2018.

**This section is mandatory. Dimensioning errors directly affect construction execution.**

## 8.1 General rules

1. Show every critical construction dimension.
2. Base dimensions on actual geometry.
3. Do not manually override dimension values to conceal geometry errors.
4. Do not duplicate dimensions without a clear purpose.
5. Do not dimension to hatch boundaries.
6. Dimension to actual construction reference points.
7. Do not allow dimensions to overlap other dimensions.
8. Do not allow dimension text to cross annotation text.
9. Do not obscure door swings, reinforcement, or critical geometry.
10. Organize dimension chains logically.

## 8.2 Dimension components and plotted settings

| Parameter | Office default |
|---|---:|
| Dimension text height | 2.5 mm |
| Arrow size | 2.5 mm |
| Extension line offset from object | 1.0 mm |
| Extension line overshoot | 1.5 mm |
| Text gap | 1.0 mm |
| Dimension lineweight | **0.00 mm** (A3) |
| Extension lineweight | **0.00 mm** (A3) |

Use one approved dimension style. These are office defaults and must be verified in actual plots.

## 8.3 Dimension spacing

Recommended minimum printed spacing:

| Dimension arrangement | Spacing |
|---|---:|
| Object to first dimension line | 10 mm |
| Between parallel dimension lines | 7 mm |
| Between outer dimension chains | 7–10 mm |
| Dimension text clearance from other text | 2 mm minimum |
| Dimension clearance from unrelated geometry | 2 mm minimum where practical |

Organize dimension chains in this order:

- **First chain:** small openings, component sizes, and offsets.
- **Second chain:** structural grid or wall-to-wall dimensions.
- **Third chain:** overall building dimensions.

Do not reverse the hierarchy without a clear reason.

## 8.4 Dimension overlap prevention

Prohibited conditions:

- Dimension text overlapping dimension lines.
- Dimension lines crossing room names.
- Dimension lines crossing grid bubbles.
- Extension lines passing through unrelated text.
- Arrowheads colliding with other arrowheads.
- Dimension strings crossing each other.
- Dimensions obscuring door swings or reinforcement.
- Multiple dimensions sharing an ambiguous endpoint.

When crowded:

1. Move the dimension chain outward.
2. Add a separate dimension row.
3. Reposition the annotation.
4. Use an enlarged detail.
5. Split the drawing into another sheet if necessary.

Never solve overcrowding by reducing text to an unreadable size.

## 8.5 Dimension text placement

- Center text above the dimension line where practical.
- Use consistent text orientation.
- Keep text readable from the bottom or right-hand side according to the adopted reading convention.
- Never rotate text randomly.
- Avoid placing text directly on an extension line.
- Use an approved text displacement or dimension-break arrangement when required.

## 8.6 Dimension precision

| Measurement | Recommended precision |
|---|---|
| Architectural dimensions | Whole mm |
| Structural dimensions | Whole mm |
| Steel fabrication | As specified by fabrication tolerances |
| Site coordinates | As required by survey |
| Levels | 0.000 m or 0.00 m |
| Slope | Percentage or ratio |
| Angles | 0.0° where required |

Avoid unnecessary decimal places.

## 8.7 Dimension notation

Use one consistent notation system:

- `3000` = 3000 mm when drawing units are mm.
- `+3.500` = elevation level.
- `±0.000` = project datum.
- `Ø100` = diameter.
- `R150` = radius.
- `2%` = slope.
- `T=120` = thickness, only if T is defined in the drawing legend.

Do not mix `3000`, `3.000`, and `3 m` in the same dimension system without a clearly stated convention.

## 8.8 Dimension priority

**Architectural plans:**
1. Overall dimensions.
2. Grid-to-grid dimensions.
3. Wall-to-wall dimensions.
4. Opening dimensions.
5. Internal room dimensions.
6. Specific construction details.

**Structural plans:**
1. Grid dimensions.
2. Column centerline positions.
3. Beam and slab dimensions.
4. Member offsets.
5. Reinforcement and connection details.

# 9. ANNOTATION, LEADER & CALLOUT STANDARD

## 9.1 General annotation rules

- Every annotation must have a clear target.
- Use leaders when the referenced element is not self-evident.
- Keep annotation text outside congested geometry where possible.
- Do not route leaders across important building elements unnecessarily.
- Do not use one leader for unrelated objects.
- Use consistent leader angles and arrow styles.
- Avoid crossing leaders.
- Keep annotation blocks aligned.

## 9.2 Leader settings

| Parameter | Office default |
|---|---:|
| Leader lineweight | **0.00 mm** (A3) |
| Arrowhead size | 2.0–2.5 mm |
| Text height | 2.5 mm |
| Landing length | 5–8 mm |
| Text clearance | 1.0 mm |

Prefer horizontal or 30°/45° leader segments. Avoid irregular zigzags. Arrowheads must touch or clearly identify the intended component.

## 9.3 Callout reference

Use consistent formats:

- `DETAIL 01 / A-501`
- `SECTION A-A / A-301`
- `ELEVATION 02 / A-201`
- `CONNECTION C01 / S-501`

Every callout must point to an existing drawing or detail. No orphaned callouts are permitted.

# 10. SYMBOLS & NOTATION STANDARD

All symbols must follow a consistent office library.

## 10.1 Grid symbols

- Use circular grid bubbles.
- Use letters for one grid direction and numbers for the perpendicular direction.
- Avoid confusing letters such as I and O where possible.
- Maintain consistent bubble sizes.
- Keep gridlines distinguishable from building outlines.
- Align grid axes across coordinated drawings.

Example: A–B–C and 1–2–3.

## 10.2 Section symbols

Include section identification, direction of view, reference drawing number, and section/detail number. The marker must not be confused with dimensions or grid markers.

## 10.3 Elevation symbols

Indicate elevation direction, reference datum, relevant drawing number where applicable, and level reference.

## 10.4 Level notation

| Notation | Meaning |
|---|---|
| ±0.000 | Project datum |
| +3.500 | 3.500 m above datum |
| -0.150 | 150 mm below datum |
| FFL | Finished Floor Level |
| SSL | Structural Slab Level |
| TOS | Top of Steel |
| TOC | Top of Concrete |
| BOP | Bottom of Pipe |

Define abbreviations in the drawing legend or project abbreviation list.

## 10.5 Door and window tags

Use unique identifiers:

- D01, D02, D03 = door types.
- W01, W02, W03 = window types.
- V01, V02 = ventilation types.

Each tag must correspond to a schedule.

## 10.6 Material notation

Material notes must specify, as applicable:

- Material type.
- Grade or class.
- Thickness.
- Dimensions.
- Finish.
- Installation method.
- Relevant specification.

Example:

**WALL TYPE W01**
- 120 mm brick masonry.
- Cement-sand plaster both sides.
- Approved wall finish.
- Refer to architectural specification.

Do not use unexplained abbreviations such as M1, F2, or T3 without a corresponding legend.

## 10.7 General symbol requirements

- Use standard symbols where available.
- Maintain identical symbol proportions across drawings.
- Avoid multiple versions of the same symbol.
- Ensure symbols remain readable at final print scale.
- Include symbols in the CAD block library.

# 11. HATCHING & MATERIAL REPRESENTATION

## 11.1 General rules

Hatching communicates material and construction conditions and must not overpower the drawing.

Recommended plotted lineweight: **0.13–0.18 mm**.

## 11.2 Hatch rules

- Use consistent patterns for identical materials.
- Maintain consistent hatch angles.
- Use appropriate scale.
- Avoid overly dense patterns.
- Do not obscure dimensions or text.
- Use solid hatch for cut materials only when the convention is defined.
- Keep hatch boundaries clean.
- Avoid overlapping hatch patterns from different objects.

## 11.3 Material representation

| Material | Representation |
|---|---|
| Concrete | Concrete aggregate pattern |
| Reinforced concrete | Concrete hatch with reinforcement notation |
| Brickwork | Masonry pattern |
| Soil | Earth pattern |
| Sand | Sand pattern |
| Steel | Solid/profile representation or defined hatch |
| Insulation | Insulation pattern |
| Timber | Wood grain pattern |
| Waterproofing | Defined membrane representation |

Maintain one approved material hatch library.

# 12. ARCHITECTURAL DRAWING STANDARD

## 12.1 Floor plans

Every architectural floor plan must include, where applicable:

- Gridlines.
- Overall dimensions.
- Internal dimensions.
- Wall thickness.
- Door and window tags.
- Room names.
- Floor levels.
- Floor finish information.
- Stair direction and numbering.
- Section references.
- Elevation references.
- North arrow.
- Relevant construction notes.

## 12.2 Wall representation

- Walls cut by the plan plane use strong outlines.
- Walls visible beyond the cut plane use lighter lines.
- Wall thickness must be dimensionally accurate.
- Wall type must be referenced or identified.
- Existing and proposed walls must be distinguishable.

## 12.3 Door and window representation

- Show door swing and opening direction.
- Show frame and leaf where relevant.
- Identify each door/window type.
- Coordinate openings with structural members.
- Provide sill and lintel levels where required.
- Provide installation details for special openings.

## 12.4 Elevations

Show building profile, floor levels, roof levels, parapet levels, door/window positions, external material finishes, relevant dimensions, vertical control dimensions, and references to sections/details.

## 12.5 Sections

Show foundation where relevant, structural slab, beam and column profiles, floor-to-floor height, ceiling height, roof structure and slope, waterproofing layers where relevant, finished and structural levels, and relevant construction details.

A section must explain vertical construction, not merely present a cut silhouette.

# 13. STRUCTURAL DRAWING STANDARD

## 13.1 General requirements

Structural drawings must communicate member designation, dimensions, material grade, reinforcement arrangement, connection configuration, structural levels, grid references, and construction requirements.

## 13.2 Concrete structure

For reinforced concrete elements, indicate:

- Concrete strength (e.g. f'c).
- Reinforcement grade.
- Main reinforcement diameter.
- Reinforcement quantity.
- Stirrup diameter and spacing.
- Concrete cover.
- Development length.
- Lap splice requirements.
- Anchorage and hook details.
- Construction joints where applicable.

Illustrative notation:

`B1 = 250 × 500 mm`  
`3D16 TOP`  
`3D16 BOTTOM`  
`D10-150 STIRRUPS`

The example is illustrative only. Reinforcement must follow the approved structural design.

## 13.3 Reinforcement drawings

- Distinguish longitudinal and transverse reinforcement.
- Use consistent bar notation.
- Indicate reinforcement layers and bar positions.
- Show hooks and anchorage where required.
- Indicate lap locations and lap lengths.
- Avoid placing reinforcement notes directly over concrete outlines.
- Provide bar bending schedules when required.

## 13.4 Steel structure

Indicate steel profile designation, material grade, member length, connection type, plate thickness, bolt diameter and grade, weld type and size, hole diameter and spacing, base plate dimensions, anchor bolt arrangement, and coating/corrosion protection.

Illustrative notation:

`IWF 300 × 150 × 6.5 × 9`  
`PL 12 mm`  
`BOLT M20`  
`WELD 6 mm FILLET`

Actual fabrication dimensions and welding requirements must be verified by the responsible structural engineer.

## 13.5 Structural details

Every structural connection detail must contain sufficient information to fabricate and install the connection without guessing.

# 14. MEP DRAWING STANDARD

## 14.1 Mechanical

Identify equipment tags, equipment location, pipe/duct size, flow direction, elevation, material, connection, support requirements, and maintenance clearance.

## 14.2 Electrical

Identify circuit numbers, cable specifications, conduit sizes, panel references, load information, equipment connection points, earthing arrangement, installation heights, and cable routes.

## 14.3 Plumbing

Identify pipe material and diameter, flow direction, pipe elevation, slope, cleanout location, valve location, equipment connection, and inspection access.

## 14.4 Fire protection

Identify sprinkler positions, smoke detector positions, fire alarm devices, fire hose cabinets, fire pumps/equipment, pipe sizes, flow direction, system zones, and installation levels.

## 14.5 MEP coordination

- Do not route pipes through beams without approved design.
- Avoid conflicts with structural members.
- Coordinate ceiling voids and equipment maintenance access.
- Identify access panels.
- Confirm penetration and sleeve locations.
- Coordinate service openings before construction.

# 15. LAYER NAMING & MANAGEMENT

References: ISO 13567-1:2017 and ISO 13567-2:2017.

## 15.1 Layer naming structure

Recommended format:

`DISCIPLINE-ELEMENT-REPRESENTATION-STATUS`

Examples:

- A-WALL-CUT-NEW
- A-WALL-EXIST
- A-DOOR
- A-WINDOW
- A-DIMS
- A-TEXT
- S-COL
- S-BEAM
- S-SLAB
- S-REBAR
- M-PIPE-CWS
- M-DUCT
- E-LIGHT
- E-POWER
- P-PIPE-CW

## 15.2 Discipline prefixes

| Prefix | Discipline |
|---|---|
| A | Architecture |
| S | Structure |
| C | Civil |
| M | Mechanical |
| E | Electrical |
| P | Plumbing |
| FP | Fire Protection |
| L | Landscape |
| G | General |
| X | External reference |

## 15.3 Layer rules

- Never place all objects on Layer 0.
- Reserve Layer 0 for block construction where appropriate.
- Use ByLayer properties.
- Do not create duplicate layers with different spelling.
- Avoid random color assignments.
- Lock completed reference layers.
- Freeze unnecessary layers in individual viewports.
- Keep dimensions and annotations on separate layers.
- Do not mix construction geometry and annotation geometry.

## 15.4 Recommended standard layers

| Layer | Description |
|---|---|
| A-WALL-CUT | Architectural cut walls |
| A-WALL-VIS | Visible walls |
| A-WALL-HID | Hidden walls |
| A-DOOR | Doors |
| A-WINDOW | Windows |
| A-FURN | Furniture |
| A-FLOOR | Floor finishes |
| A-CEIL | Ceiling |
| A-ROOF | Roof |
| A-STAIR | Stairs |
| A-DIMS | Architectural dimensions |
| A-TEXT | Architectural text |
| A-GRID | Gridlines |
| A-HATCH | Material hatching |
| A-ANNO | General annotations |
| S-COL | Columns |
| S-BEAM | Beams |
| S-SLAB | Slabs |
| S-FOUND | Foundations |
| S-REBAR | Reinforcement |
| S-STEEL | Steel structure |
| S-BOLT | Bolts |
| S-WELD | Welds |
| S-DIMS | Structural dimensions |
| S-TEXT | Structural annotations |
| M-PIPE | Mechanical piping |
| M-DUCT | Ductwork |
| E-LIGHT | Lighting |
| E-POWER | Electrical power |
| E-CABLE | Cable routes |
| P-PIPE | Plumbing pipes |
| FP-PIPE | Fire protection pipes |
| FP-DEVICE | Fire protection devices |
| G-TITLE | Title block |
| G-BORDER | Drawing border |
| X-REF | External references |

Maintain the final layer table in a shared office template. Do not reinvent it for each project.

# 16. BLOCKS & CAD LIBRARY

## 16.1 Standard blocks

Frequently used objects should be standardized as blocks:

- Doors and windows.
- Sanitary fixtures.
- Furniture.
- Structural symbols.
- Grid bubbles.
- Section markers.
- Elevation markers.
- Electrical symbols.
- Plumbing symbols.
- Fire protection symbols.

## 16.2 Block rules

- Use descriptive block names.
- Use consistent insertion points.
- Avoid unnecessary nested blocks.
- Use dynamic blocks when they provide clear benefits.
- Avoid exploding standard blocks.
- Keep block geometry clean.
- Avoid duplicate definitions.
- Do not add project-specific geometry to the general library without approval.

## 16.3 Block naming

Examples:

- A-DOOR-D01
- A-WINDOW-W01
- A-TOILET-WC01
- S-COL-C01
- G-SECTION-MARKER
- E-LIGHT-L01

# 17. DRAWING COMPOSITION & VISUAL CLARITY

## 17.1 General composition

Every drawing must have a clear focal point, consistent margins, balanced white space, logical arrangement, readable title hierarchy, consistent alignment, clear dimension hierarchy, and no unnecessary visual clutter.

## 17.2 Alignment

- Align similar views wherever practical.
- Align drawing titles and annotation blocks.
- Align schedules and tables.
- Maintain consistent spacing between views.
- Avoid random placement.

## 17.3 White space

Use white space to separate different views, details, annotation groups, dimension systems, schedules, and drawing notes. Do not fill every available area with information.

## 17.4 Overlap prohibition

The following are automatic drawing-quality failures:

1. Text overlaps text.
2. Dimension text overlaps dimension lines.
3. Dimension chains overlap each other.
4. Leaders cross unrelated annotations.
5. Grid bubbles collide with drawing borders.
6. Section markers overlap building geometry ambiguously.
7. Hatch obscures construction information.
8. Symbols overlap dimensions.
9. Title blocks overlap drawing content.
10. PDF clipping removes important information.

Every sheet must pass visual inspection at actual print size.

# 18. DRAWING NUMBERING & REVISION CONTROL

## 18.1 Drawing numbering

Recommended format:

`PROJECT-DISCIPLINE-SERIES-NUMBER`

Examples:

- PRJ-A-101
- PRJ-A-201
- PRJ-S-101
- PRJ-S-501
- PRJ-M-101
- PRJ-E-101
- PRJ-P-101

## 18.2 Drawing series

| Series | Content |
|---|---|
| 000 | General information |
| 100 | Plans |
| 200 | Elevations |
| 300 | Sections |
| 400 | Schedules |
| 500 | Construction details |
| 600 | Special details |
| 700 | Specifications and diagrams |

## 18.3 Revision rules

Every revision must include revision identifier, date, description of changes, drawn by, checked by, and approved by.

Revision clouds may identify changes. Never overwrite an issued drawing without updating its revision status.

## 18.4 Drawing status

| Status | Meaning |
|---|---|
| WIP | Work in Progress |
| IFR | Issued for Review |
| IFA | Issued for Approval |
| IFC | Issued for Construction |
| ASB | As-Built |

Only drawings formally approved and released as IFC may be used as the controlling construction drawing, subject to the project's document-control procedure.

# 19. XREF & FILE MANAGEMENT

## 19.1 XREF rules

- Use relative paths.
- Avoid unnecessary duplicate references.
- Maintain clear reference names.
- Avoid circular XREFs.
- Confirm all references load correctly.
- Bind or package references when required for final issue.
- Do not use temporary desktop paths.

## 19.2 File naming

Recommended:

`PROJECT-DISCIPLINE-DRAWINGNUMBER-REVISION.dwg`

Example:

`WAREHOUSE-A-A101-REV00.dwg`

PDF naming must follow the same convention.

## 19.3 Project directory

Recommended structure:

```text
01_GENERAL
02_ARCHITECTURAL
03_STRUCTURAL
04_CIVIL
05_MECHANICAL
06_ELECTRICAL
07_PLUMBING
08_FIRE_PROTECTION
09_LANDSCAPE
10_XREF
11_BLOCK_LIBRARY
12_PDF_ISSUED
13_REVISION_HISTORY
14_AS_BUILT
```

Keep working files separate from formally issued files.

# 20. PLOTTING & PDF OUTPUT STANDARD

## 20.1 Plot settings

- Plot area: Layout.
- Plot scale: 1:1.
- Correct sheet size and orientation.
- Approved CTB.
- Plot with lineweights enabled.
- Plot object lineweights.
- Check transparency settings.
- Use vector PDF output where practical.
- Confirm fonts and symbols render correctly.

## 20.2 PDF verification

Before issuing a PDF:

1. Check sheet size.
2. Check drawing orientation.
3. Check lineweight hierarchy.
4. Check text legibility.
5. Check dimension accuracy.
6. Check hatch density.
7. Check title block.
8. Check revision number.
9. Check page numbering.
10. Check clipping.

## 20.3 Print test

Print at least one representative sheet at actual scale before formal issue. A drawing that looks good when zoomed in on a monitor but is unreadable on paper is not acceptable.

# 21. CONSTRUCTION DRAWING COMPLETENESS

A drawing is not complete merely because its geometry is finished.

Each construction drawing must communicate, where applicable:

- What is being built?
- Where is it located?
- What are its dimensions?
- What materials are used?
- What are the material specifications?
- What is its elevation?
- How is it assembled?
- How is it connected to adjacent elements?
- How is it installed?
- What tolerances apply?
- What finish is required?
- Which other drawings must be referenced?

If the construction team must guess a critical item, the drawing is incomplete.

## 21.1 Detail drawing requirements

A construction detail should show enlarged geometry, material layers, dimensions, levels, thicknesses, connection details, fixing methods, sealant/waterproofing where applicable, construction notes, and references to applicable specifications.

## 21.2 Typical details

**Architecture:**
- Wall-to-slab junction.
- Wall-to-beam junction.
- Door jamb.
- Window jamb and sill.
- Toilet waterproofing.
- Roof edge.
- Parapet.
- Staircase.
- Handrail.
- Ceiling junction.
- Floor finish transition.

**Structure:**
- Beam-column connection.
- Beam reinforcement.
- Column reinforcement.
- Slab reinforcement.
- Foundation.
- Base plate.
- Anchor bolt.
- Steel connection.
- Construction joint.

**MEP:**
- Pipe support.
- Pipe sleeve.
- Drainage connection.
- Cleanout.
- Equipment installation.
- Cable tray support.
- Panel installation.
- Sprinkler installation.
- Duct support.

# 22. CAD CLEANLINESS & PERFORMANCE

Before issue, perform:

- AUDIT.
- PURGE.
- OVERKILL where appropriate.
- XREF validation.
- Missing font check.
- Missing image check.
- Unused layer review.
- Duplicate object review.
- Block validation.
- Dimension style validation.
- Linetype validation.

Additional rules:

- Remove temporary geometry.
- Remove unnecessary construction lines.
- Remove unused blocks.
- Avoid excessive proxy objects.
- Avoid unnecessary exploded geometry.
- Avoid duplicate dimensions.
- Keep file size manageable.
- Save a clean final DWG.

Never run cleanup commands blindly on critical geometry or live references. Inspect the result.

# 23. QUALITY CONTROL & DRAWING AUDIT

Every drawing must pass three levels of review.

## Level 1 — Drafting QC

**Responsible:** Drafter.

Check:

- Correct layers.
- Correct lineweights.
- Correct text styles.
- Correct dimensions.
- Correct symbols.
- No overlapping annotations.
- No missing references.
- Correct sheet composition.
- Correct plotting.

## Level 2 — Technical QC

**Responsible:** Engineer / Architect / Discipline Coordinator.

Check:

- Design accuracy.
- Dimension consistency.
- Material specifications.
- Structural coordination.
- MEP coordination.
- Constructability.
- Detail completeness.
- Compliance with applicable technical standards.

## Level 3 — Final Approval

**Responsible:** Project Leader / Authorized Technical Approver.

Check:

- Scope completeness.
- Drawing coordination.
- Revision status.
- Construction readiness.
- Document consistency.
- Formal approval.

A drawing cannot be released simply because it has passed visual QC.

# 24. MANDATORY PRE-ISSUE CHECKLIST

## A. CAD setup

- [ ] Model geometry is 1:1.
- [ ] Units are correctly defined.
- [ ] Coordinates are consistent.
- [ ] Layers follow office standards.
- [ ] XREF paths are valid.
- [ ] No missing fonts or images.

## B. Graphic standards

- [ ] Lineweight hierarchy is correct.
- [ ] Linetypes are distinguishable.
- [ ] Text styles are standardized.
- [ ] Text sizes are readable.
- [ ] Hatch patterns are controlled.
- [ ] Symbols are standardized.

## C. Dimension & annotation

- [ ] Dimensions match actual geometry.
- [ ] No duplicate or contradictory dimensions.
- [ ] No overlapping dimension text.
- [ ] No crossing dimension chains.
- [ ] No overlapping leaders.
- [ ] All callouts point to valid details.
- [ ] All abbreviations are defined.

## D. Technical completeness

- [ ] All critical dimensions are shown.
- [ ] Material specifications are identified.
- [ ] Levels are identified.
- [ ] Construction details are complete.
- [ ] Connections are explained.
- [ ] Discipline coordination is completed.
- [ ] Construction sequence or installation constraints are addressed where necessary.

## E. Documentation

- [ ] Drawing number is correct.
- [ ] Revision is correct.
- [ ] Title block is complete.
- [ ] Drawn/checked/approved fields are complete.
- [ ] Drawing status is correct.
- [ ] Sheet number is correct.

## F. Plotting

- [ ] Correct paper size.
- [ ] Correct orientation.
- [ ] Correct plotting scale.
- [ ] Correct CTB.
- [ ] Lineweights are visible.
- [ ] Text is readable.
- [ ] No clipping.
- [ ] PDF is checked at 100% view or actual print size.

**A drawing with any unresolved critical error must not be issued for construction.**

# 25. FINAL OFFICE RULES — NON-NEGOTIABLE

1. One project must use one approved CAD template.
2. One discipline must use one approved layer standard.
3. One annotation category must use one approved text style.
4. All model geometry must be drawn 1:1.
5. All dimensions must reflect actual geometry.
6. All dimensions and annotations must remain visually separated.
7. No overlapping text, dimension, leader, or symbol is permitted.
8. All cut elements must have a clear visual hierarchy.
9. All lineweights must be controlled by the approved plotting standard.
10. All construction details must be sufficiently complete for execution.
11. All drawings must be coordinated across disciplines.
12. All issued drawings must have revision control.
13. All issued PDFs must be checked against the source DWG.
14. All construction-critical information must be unambiguous.
15. All drawing packages must pass the pre-issue checklist.

# 26. REFERENCE STANDARDS

The following standards form the technical reference framework. Verify the applicable edition and project-specific requirements before formal adoption.

| Standard | Subject |
|---|---|
| ISO 128-2:2022 | General drawing presentation and line conventions |
| ISO 129-1:2018 | Dimensions and tolerances presentation |
| ISO 3098-1:2015 | Technical lettering |
| ISO 5455:1979 | Drawing scales |
| ISO 5457:1999 | Drawing sheet sizes and layout |
| ISO 7200:2004 | Title block and document header data |
| ISO 13567-1:2017 | CAD layer organization principles |
| ISO 13567-2:2017 | CAD layer organization for construction documentation |
| ISO 3766:2003 | Simplified representation of concrete reinforcement |

Additional applicable Indonesian regulations and SNI standards must be selected according to project type, structural system, materials, building function, and discipline.

**Important:** This office manual establishes drafting and documentation conventions. It does not replace structural design codes, building regulations, material standards, fire safety requirements, or engineering calculations. The applicable edition and project-specific requirements must be verified by the responsible engineer.

---

# DOCUMENT CONTROL

**Document Owner:** Engineering Department  
**Document Controller:** Project Engineering / Technical Office  
**Approval Authority:** Authorized Technical Manager

**Implementation principle:** No drawing shall be released for construction unless it complies with this standard or has an explicitly documented and approved exception.

---

# AMENDMENT A1 (project instruction, 2026-12-05)

Overrides §3.3 and §4.1 where they conflict:

- **All sheets are issued and printed on A3** (420 × 297 mm, landscape default).
- **Scale follows the sheet:** each view uses the largest scale that fits A3 legibly.
  Preferred order: 1:5, 1:10, 1:20, 1:25, 1:50, 1:75, 1:100, 1:125, 1:150, 1:200.
- Scale stated per view (§4.2 rule 5) and in the title block ("AS SHOWN" for mixed-scale sheets).
- Text heights of §7.2 remain mandatory at A3 print size (min 1.8 mm, general 2.5 mm).

---

# AMENDMENT A2 (project instruction, 2026-12-05) — HARDCORE VISUAL AUDIT, RELEASE BLOCKER

Reason: visual errors (leaders crossing dimension text and other leaders, dimension line striking a view title,
labels touching) passed the earlier QC. Effective immediately, **no sheet may be released (IFR, IFA or IFC) until it
passes the hardcore visual audit**:

1. Automated audit (`icsqa`, rules HVA-001…HVA-009) reports **zero findings, including MEDIUM**, measured in printed
   (paper) space:
   - no leader through any text except its own; no leaders crossing each other; no leader crossing a dimension or
     extension line; no leader cutting through more than 3 drawing lines;
   - no dimension or extension line through text; no linework through text;
   - printed text clearance ≥ 1.0 mm; leaders point at drawn geometry; no text clipped by a viewport.
2. Every sheet is inspected zoomed (review tiles, ≥ 200 dpi) by the drafter and the result recorded as **HUM-004**
   (name, role, date) before issue. Automated PASS alone is not sufficient.
3. A set that fails 1 or 2 is not sent, not even as a preview, except explicitly labelled "WIP — NOT FOR REVIEW".

---

# AMENDMENT A3 — annotation lineweight 0.00 mm (2026-12-05)

Supersedes §5.1, §5.2, §8 and §9.2 values for annotation.

| Element | Layer class | DXF lineweight | Plot |
|---|---|---:|---|
| Dimension line | `*-DIMS*`, dimstyle DIMLWD | 0 | 0.00 mm = thinnest line the device prints |
| Extension line | dimstyle DIMLWE | 0 | 0.00 mm |
| Leader / label line, tag circle | `*-ANNO*`, `*-LDR*`, `*-LEADER*` | 0 | 0.00 mm |
| Text / annotation linework | `*-TEXT*` | 0 | 0.00 mm |

Hard rules:
1. DIMLWD = DIMLWE = 0 in the office dimension style; ByLayer/ByBlock allowed only if they resolve to a layer at 0.
2. Annotation layers above carry lineweight 0 only; DEFAULT (-3) or any other value is non-compliant.
3. No per-entity lineweight override on dimensions, leaders or annotation linework.
4. Enforced by engine rules **DIM-008 (HIGH → gate FAIL)** and **LAY-003**. A set failing them may not be released.
5. PDF renderers clamp 0.00 mm to their minimum hairline (ezdxf PyMuPDF backend: 0.05 mm); this is accepted.

