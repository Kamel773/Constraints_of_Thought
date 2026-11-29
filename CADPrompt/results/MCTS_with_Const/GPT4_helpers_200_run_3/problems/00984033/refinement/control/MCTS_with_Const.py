import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_dia = 0.301003
hole_radius = hole_dia / 2
num_holes = 3

# Hole positioning
first_hole_x = 0.446488      # distance from left edge to first hole center (along X)
first_hole_y = 0.050167      # distance from top edge to hole center (along Z)
hole_spacing = hole_dia + 0.050167  # center-to-center spacing along X

# Build solid plate (centered at (0,0,0))
plate = cq.Workplane('XY').box(length, width, height)

# Calculate hole centers in the XY plane (top face is at Z=+height/2)
hole_centers = []
for i in range(num_holes):
    cx = -length/2 + first_hole_x + i * hole_spacing
    cy = 0  # centered across width
    hole_centers.append((cx, cy))

# Place holes on the top face, pushPoints uses local workplane XY (plate centered at origin)
result = plate.faces('>Z').workplane(origin=(0,0,height/2)).pushPoints(hole_centers).hole(hole_dia)

# Rotate the final part 180 degrees around Z axis
result = result.rotate((0,0,0), (0,0,1), 180)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
