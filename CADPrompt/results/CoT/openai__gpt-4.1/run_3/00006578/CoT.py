import cadquery as cq

# Prism dimensions
length = 1.5
width = 1.02857
height = 0.17143

# Hole parameters
d_hole = 0.095635
# Insets
inset_x = 0.263507
inset_y = 0.219429

# Create the rectangular prism
prism = cq.Workplane("XY").box(length, width, height)

# Z height for holes (top face)
hole_z = height / 2

# Corner positions (relative to center)
x1 = (length / 2) - inset_x
y1 = (width / 2) - inset_y
holes = [
    ( x1,  y1),  # Top right
    (-x1,  y1),  # Top left
    (-x1, -y1),  # Bottom left
    ( x1, -y1)   # Bottom right
]

# Add holes
prism = (
    prism.faces(">Z")
         .workplane(centerOption="CenterOfMass")
         .pushPoints(holes)
         .hole(d_hole)
)

# Export as STL
prism.val().exportStl("CoT.stl")
