import cadquery as cq

# Define dimensions
square_length = 1.1056
square_width = 1.22951
tab_length = 1.76342
tab_width = 0.368852
tab_height = 2 * tab_width
extrusion_depth = 0.122951

# Create the main square and two tabs as wires, then extrude together
result = (
    cq.Workplane('XY')
    .rect(square_length, square_width)
    .rect(tab_length, tab_height)
    .translate((-(square_length / 2 + tab_length / 2), 0, 0))
    .add(
        cq.Workplane('XY')
        .rect(tab_length, tab_height)
        .translate(((square_length / 2 + tab_length / 2), 0, 0))
    )
    .combine()  # Combine wires into a single profile
    .extrude(extrusion_depth)
)

result.val().exportStl("CTP.stl")