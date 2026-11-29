import cadquery as cq

# Parameters
en_length = 0.66788  # length in X direction
en_width = 0.75      # width in Y direction
en_height = 0.32847  # extrusion height in Z direction

# Create the centered extruded rectangle
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(en_length, en_width, forConstruction=False)
    .extrude(en_height)
)

# Export as STL
result.val().exportStl("ToT.stl")