import cadquery as cq

# Parameters
height = 1.5  # length of the cylinder
outer_diameter = 0.75
inner_diameter = 0.3125

# Create the outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter/2).extrude(height)
# Hollow it out by subtracting the inner cylinder
hollow_cyl = outer_cyl.faces('>Z').workplane().circle(inner_diameter/2).cutThruAll()
# Reorient the cylinder horizontally (along X axis)
horiz_cyl = hollow_cyl.rotate((0,0,0), (0,1,0), 90)

# Export as STL
horiz_cyl.val().exportStl("ToT.stl")