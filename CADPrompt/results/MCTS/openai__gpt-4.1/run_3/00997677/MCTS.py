import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
col_margin = 0.055864

# Create the base rectangle and extrude
part = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Calculate x positions for columns (symmetrical, at each end along X axis)
col_x_offset = (base_length / 2) - (col_margin + col_length / 2)
col_y_offset = 0  # centered in Y

# Y position: columns are centered along Y
positions = [
    ( col_x_offset, col_y_offset),  # Right end
    (-col_x_offset, col_y_offset)   # Left end
]

# Add the two columns
for x, y in positions:
    part = (
        part
        .faces('>Z')
        .workplane(centerOption="CenterOfMass")
        .center(x, y)
        .rect(col_length, col_width)
        .extrude(col_height)
    )

# Translate assembly so that the base of the columns aligns with the bottom of the base rectangle
# The columns start on top of the base, so shift down by base_thickness
part = part.translate((0, 0, -base_thickness))

# Export to STL
part.val().exportStl("MCTS.stl")