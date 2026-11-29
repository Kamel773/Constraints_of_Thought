import cadquery as cq

# Rectangle dimensions
length = 1.5
width = 0.016304
height = 1.22283

# Hole parameters
hole_diameter = 0.130435
hole_spacing = 0.195652
num_holes = 3
first_hole_offset = 0.433378

# Create the main rectangular solid
rect = cq.Workplane("XY").box(length, width, height)

# Calculate X (length) and Y (width) positions for holes
x_hole = -length/2 + first_hole_offset  # Offset from the left edge
# Holes are centered in Y (width)
y_hole = 0
# Calculate Z positions for holes (centered along height, spaced by hole_spacing)

z_holes = []
start_z = -height/2 + hole_diameter/2  # Start close to the bottom, but can be adjusted
for i in range(num_holes):
    z = start_z + i * hole_spacing
    z_holes.append(z)

# Drill the holes
for z_hole in z_holes:
    rect = rect.faces(">Y").workplane(centerOption="CenterOfMass").pushPoints([(x_hole, z_hole)]).hole(hole_diameter)

# Export the object to STL
rect.val().exportStl("ToT.stl")