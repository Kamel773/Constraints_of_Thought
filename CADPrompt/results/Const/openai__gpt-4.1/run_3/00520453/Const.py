import cadquery as cq

# Step 1: Define dimensions
base_length = 0.95149  # Base of the isosceles triangle
height = 0.15482      # Height from base to apex
extrude_length = 0.11183  # Extrusion thickness

# Step 2: Calculate triangle vertices for centroid at origin, base on X axis
# Let the base be from ( -base_length/2, -h_c ) to ( +base_length/2, -h_c )
# The apex is at (0, apex_y)
# The centroid of a triangle with vertices (A, B, C) is (A+B+C)/3
# Let base_y = -h_c, apex_y = 2*h_c, so that:
#   ( (-b/2, -h_c) + (b/2, -h_c) + (0, 2*h_c) ) / 3 = (0,0)
# Compute h_c:
#   y_centroid = ( -h_c + -h_c + 2*h_c ) / 3 = 0 => -h_c + -h_c + 2*h_c = 0 => 0
# So h_c is arbitrary, but let's solve for base at y = -h_c and apex at y = 2*h_c
# The vertical distance from base to apex = 2*h_c - (-h_c) = 3*h_c = height => h_c = height / 3
h_c = height / 3
base_y = -h_c
apex_y = 2 * h_c

# Vertices: left base, right base, apex (counterclockwise)
pt1 = (-base_length/2, base_y)
pt2 = (base_length/2, base_y)
pt3 = (0, apex_y)

# Step 3: Create the triangle profile
triangle_wire = cq.Workplane("XY").polyline([pt1, pt2, pt3]).close()

# Step 4: Extrude along Z axis
solid = triangle_wire.extrude(extrude_length)

# Export to STL
solid.val().exportStl("Const.stl")