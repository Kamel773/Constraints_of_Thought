import cadquery as cq

# Parameters
outer_diameter = 0.75
inner_diameter = 0.3125
height = 1.5

# Create the outer cylinder
outer_cyl = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)

# Hollow out the cylinder
hollow_cyl = outer_cyl.faces('>Z').workplane().circle(inner_diameter / 2).cutThruAll()

# Rotate to orient horizontally (along X axis)
horizontal_cyl = hollow_cyl.rotate((0, 0, 0), (0, 1, 0), 90)

# Export as STL
horizontal_cyl.val().exportStl("CoT.stl")
