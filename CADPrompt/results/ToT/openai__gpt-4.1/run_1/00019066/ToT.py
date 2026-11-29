import cadquery as cq

# Dimensions for base rectangle
length = 0.345      # length of base
width = 0.0024      # width of base
thickness = 0.001   # minimal extrusion thickness

# Dimensions for rod
rod_x = 0.00375               # width of rod (X)
rod_y = 0.0075                # depth of rod (Y)
rod_height = 0.345 * 3        # height of rod (Z) = 3 * base length = 1.035

# Create base rectangle (extruded minimally)
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Rod position: Place at one corner (we'll use (-length/2, -width/2))
rod_pos_x = -length/2
rod_pos_y = -width/2

# Place the rod at that corner, sitting on top of the base
rod = (
    cq.Workplane("XY")
    .transformed(offset=(rod_pos_x, rod_pos_y, thickness))
    .box(rod_x, rod_y, rod_height)
)

# Combine base and rod
model = base.union(rod)

# Export as STL
model.val().exportStl("ToT.stl")