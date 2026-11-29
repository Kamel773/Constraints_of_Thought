from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.20302 units by 0.55872 units to create the table top.
table_top_sketch = cq.Sketch()
table_top_sketch.rect(1.20302, 0.55872)

# Step 2: Extrude the table top sketch to a height of 0.020134 units to create the table top with the specified thickness.
table_top = cq.Workplane("XY").placeSketch(table_top_sketch).extrude(0.020134)

# Step 3: Create four extruded squares with dimensions 0.060403 units by 0.060403 units by 0.75 units to form the table legs.
table_legs = (
    cq.Workplane("XY")
    .rect(0.060403, 0.060403)
    .extrude(0.75)
)

# Assemble the table by positioning the legs at each corner of the table top
assembly = (
    table_top
    .union(
        table_legs.translate((0.5 * 1.20302 - 0.5 * 0.060403, 0.5 * 0.55872 - 0.5 * 0.060403, -0.75)))
    .union(
        table_legs.translate((0.5 * 1.20302 - 0.5 * 0.060403, -0.5 * 0.55872 + 0.5 * 0.060403, -0.75)))
    .union(
        table_legs.translate((-0.5 * 1.20302 + 0.5 * 0.060403, 0.5 * 0.55872 - 0.5 * 0.060403, -0.75)))
    .union(
        table_legs.translate((-0.5 * 1.20302 + 0.5 * 0.060403, -0.5 * 0.55872 + 0.5 * 0.060403, -0.75)))
)

# Save the output as an STL file
assembly.val().exportStl("MCTS.stl")