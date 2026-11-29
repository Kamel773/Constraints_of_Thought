import cadquery as cq

# Cylinder parameters
cyl_diameter = 0.6
cyl_height = 1.5

# Cutout parameters
cut_length = 0.235            # Along X (approx 1/4th diameter)
cut_width = cyl_diameter      # Along Y (same as cylinder diameter)
cut_height = 0.292           # Along Z (approx 1/5th height)

# Create base cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter/2).extrude(cyl_height)

# The cutout is a box that starts at the top center and extends downward
# The box's center needs to be at (X: cut_length/2, Y: 0, Z: cyl_height - cut_height/2)
cutout = (
    cq.Workplane("XY")
    .center(cut_length/2, 0)
    .box(cut_length, cut_width, cut_height)
    .translate((0,0,cyl_height - cut_height/2))
)

# Cut the box from the cylinder
result = cylinder.cut(cutout)

# Export as STL
result.val().exportStl("ToT.stl")