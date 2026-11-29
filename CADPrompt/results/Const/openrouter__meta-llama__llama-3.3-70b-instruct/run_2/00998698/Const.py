# Import the necessary module
from cadquery import cq

# Step 1: Create a rectangular sketch with specified dimensions
rect = cq.Workplane("XY").rect(0.5, 0.433013)

# Step 2: Extrude the rectangle to create a solid
rect_extruded = rect.extrude(0.125)

# Step 3: Fillet the extruded rectangle to create an octagonal shape
octagon = rect_extruded.fillet(0.0625).faces("<Z").wires()

# Step 4: Offset the wires of the octagonal shape
octagon_offset = octagon.offset2D(-0.0625)

# Step 5: Cut through all the objects
octagon_cut = octagon_offset.cutThruAll()

# Step 6: Extrude the resulting octagonal sketch upwards by a small amount
octagon_extruded = octagon_cut.extrude(0.125)

# Step 7: Draw two large, regular hexagons with specified diameter
hex1 = cq.Workplane("XY").polygon(6, 0.25).center(0.25, 0.2165065).extrude(0.75)
hex2 = cq.Workplane("XY").polygon(6, 0.25).center(-0.25, -0.2165065).extrude(0.75)

# Step 8: Combine and align hexagons with the octagonal surface
result = octagon_extruded.union(hex1).union(hex2)

# Export the result as an STL file
result.val().exportStl("Const.stl")