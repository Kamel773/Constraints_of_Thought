from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of approximately 0.03547 units in length and 1.27689 units in width to form the base shape of the thin plate.
result = cq.Workplane("XY").rect(1.27689, 0.03547)

# Step 2: Extrude the base sketch to a height of approximately 0.14188 units to form the thin plate.
result = result.extrude(0.14188)

# Step 3: Sketch two symmetric rectangles with dimensions of 0.03547 units in length and 0.5677508 units in width on the extruded plate, positioned to create two rectangular holes with a padding of approximately 0.047292 units between them,
holes = (
    cq.Workplane("XY")
    .rect(0.5677508, 0.03547)
    .extrude(-0.094585)
    .translate((-(1.27689 - 0.5677508 - 0.047292) / 2, 0, 0))
    .union(
        cq.Workplane("XY")
        .rect(0.5677508, 0.03547)
        .extrude(-0.094585)
        .translate(((1.27689 - 0.5677508 - 0.047292) / 2, 0, 0))
    )
)

# Step 4: Extrude the two symmetric rectangles negatively to create the rectangular holes in the original extruded shape and then translate the final part to the specified offset position.
result = result.cut(holes).translate((0, 0.111555, -0.14188 / 2))
result.val().exportStl("MCTS.stl")