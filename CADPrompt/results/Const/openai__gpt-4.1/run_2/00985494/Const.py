import cadquery as cq

# Step 1: Define key dimensions
bottom_length = 0.495408
top_length = 0.148743
trapezium_height = 0.233091
prism_width = 0.744939

# Step 2: Construct 2D trapezium centered at origin in XY plane
# The trapezium's base is at y = -trapezium_height/2, top is at y = +trapezium_height/2
# Points are defined counterclockwise starting from bottom-left
bl = (-bottom_length/2, -trapezium_height/2)
br = (bottom_length/2, -trapezium_height/2)
tr = (top_length/2, trapezium_height/2)
tl = (-top_length/2, trapezium_height/2)
trapezium_pts = [bl, br, tr, tl]

result = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
    .extrude(prism_width, both=True)
)

# Export as STL
result.val().exportStl("Const.stl")