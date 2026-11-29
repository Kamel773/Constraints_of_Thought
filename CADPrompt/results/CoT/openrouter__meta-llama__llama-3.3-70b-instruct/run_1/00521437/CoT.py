import cadquery as cq

# Create an extruded rectangle
result = (
    cq.Workplane('XY')
    .rect(0.03547, 1.27689)
    .extrude(0.14188)
)

# Sketch two symmetric rectangles
result = (
    result
    .faces('>Z')
    .rect(0.03547, 0.5677508, forConstruction=True)
    .vertices()
    .rect(0.03547, 0.5677508)
    .extrude(-0.094585)
)

# Position the holes
result = (
    result
    .faces('>Z')
    .workplane()
    .center(0.03547/2 + 0.047292/2 + 0.5677508/2, 0)
    .rect(0.03547, 0.5677508)
    .extrude(-0.094585)
)

# Mirror the hole to the other side
result = (
    result
    .faces('>Z')
    .workplane()
    .center(-0.03547/2 - 0.047292/2 - 0.5677508/2, 0)
    .rect(0.03547, 0.5677508)
    .extrude(-0.094585)
)

# Translate the final part
result = (
    result
    .translate((0, 0.111555, 0.14188/2))
)

# Export the result
result.val().exportStl('CoT.stl')