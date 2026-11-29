import cadquery as cq

# Create the main base solid
base = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.25)

# Create the cutout as a solid, positioned correctly
cutout = cq.Workplane('XY').center(0, 0.125).rect(0.25, 0.25).extrude(0.25)

# Subtract the cutout from the base
result = base.cut(cutout)

# Export to STL
result.val().exportStl('CoV.stl')