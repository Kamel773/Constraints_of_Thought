import cadquery as cq

# Parameters
length = 1.125
width = 1.5
extrude_height = 0.039474
hole_diameter = 0.059211
inset_x = 0.108553  # from left edge
inset_y = 0.098684  # from bottom/top edge

# Step 1: Create base rectangle
base = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Step 2: Extrude base to specified height
base = base.extrude(extrude_height)

# Step 3: Determine hole positions (top and bottom, inset from left and from edges)
top_hole_center = (-(length/2) + inset_x, (width/2) - inset_y)
bottom_hole_center = (-(length/2) + inset_x, -(width/2) + inset_y)

# Step 4 & 5: Cut holes through the part
base = (
    base.faces("+Z")
    .workplane()
    .pushPoints([top_hole_center, bottom_hole_center])
    .hole(hole_diameter, extrude_height + 1)  # extrude more than thickness to ensure through
)

# Export as STL
base.val().exportStl("Const.stl")