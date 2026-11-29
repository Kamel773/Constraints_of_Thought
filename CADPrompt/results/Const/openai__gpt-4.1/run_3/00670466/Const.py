import cadquery as cq

# Step 1: Define base length and height
triangle_base = 0.150756
triangle_height = 1.5
extrude_height = 0.188445

# Step 2: Define triangle vertices
half_base = triangle_base / 2
vertex1 = (-half_base, 0)
vertex2 = (half_base, 0)
vertex3 = (0, triangle_height)

# Step 3: Sketch the triangle in the XY plane
triangle_wire = cq.Workplane("XY").polyline([vertex1, vertex2, vertex3, vertex1]).close()

# Step 4: Extrude the triangle
result = triangle_wire.extrude(extrude_height)

# Export as STL
result.val().exportStl("Const.stl")