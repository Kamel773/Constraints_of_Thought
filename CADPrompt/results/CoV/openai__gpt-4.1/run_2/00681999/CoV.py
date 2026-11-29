import cadquery as cq

# Create the base rectangle and extrude it
base = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.25)

# Create the cut rectangle, extruded through the base
cut = cq.Workplane('XY').rect(0.25, 0.25).translate((0, 0.125, 0)).extrude(0.26)

# Subtract the cut from the base
result = base.cut(cut)

# Export as STL
result.val().exportStl('CoV.stl')