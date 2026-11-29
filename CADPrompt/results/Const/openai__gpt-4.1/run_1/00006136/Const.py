import cadquery as cq

# Step 1: Define the 2D sketch plane (XY plane)
wp = cq.Workplane("XY")

# Step 2-4: Draw the right triangle with base 1.04094 and height 0.465517, base starting at origin
# The vertices are: (0,0), (1.04094,0), (0,0.465517)
triangle = (
    wp.polyline([
        (0, 0),                # Origin
        (1.04094, 0),         # End of base
        (0, 0.465517),        # Top of height
        (0, 0)                # Close the loop
    ]).close()
)

# Step 5: Extrude the triangle profile by 0.75 units along Z+
solid = triangle.extrude(0.75)

# Export the solid as STL
solid.val().exportStl("Const.stl")