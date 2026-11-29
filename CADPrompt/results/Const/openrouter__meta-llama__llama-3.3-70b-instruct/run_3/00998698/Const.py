from cadquery import cq

# Step 1: Create a rectangular sketch with specified dimensions.
rect = cq.Workplane("XY").rect(0.5, 0.433013)

# Step 2: Cut out small right-angle triangles from each corner of the rectangle.
# To create an octagonal surface, we need to cut out four small right-angle triangles
# from each corner of the rectangle. We can achieve this by first extruding the rectangle to create a solid,
# and then applying the fillet.
octagon = rect.extrude(0.125)

# Step 3: Apply fillet to the extruded rectangle to create an octagonal surface.
octagon = octagon.fillet(0.05)

# Step 4: Draw two large, regular hexagons on opposite ends of the octagonal surface.
# To draw two large, regular hexagons, we can use the `polygon` method with 6 sides.
hexagon1 = cq.Workplane("XY").polygon(6, 0.25).extrude(0.75)
hexagon2 = cq.Workplane("XY").polygon(6, 0.25).extrude(0.75)

# To place the hexagons symmetrically on opposite ends of the octagonal surface,
# we need to translate them along the X-axis.
hexagon1 = hexagon1.translate((0.25, 0, 0.125))
hexagon2 = hexagon2.translate((-0.25, 0, 0.125))

# Step 5: Combine all the shapes into a single solid object.
solid = octagon.union(hexagon1).union(hexagon2)

# Export the solid object as an STL file.
solid.val().exportStl("Const.stl")