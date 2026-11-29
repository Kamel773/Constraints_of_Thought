import cadquery as cq

# Parameters
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
col_margin = 0.055864

# Create base rectangle and extrude to form base plate
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Positions for columns (symmetrically at each short end, with margin)
x_offset = (base_length / 2) - (col_length / 2) - col_margin
y_offset = 0  # Centered along width

# Create the two columns on top of the base
cols = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    # First column at one end
    .center(-x_offset, y_offset)
    .rect(col_length, col_width)
    .extrude(col_height)
    # Second column at the other end
    .workplane(offset=0).center(2 * x_offset, 0)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine base and columns
assembly = base.union(cols)

# Translate so that the bottom of the columns is flush with the bottom of the base
# Columns start at Z=base_thickness, so move down by base_thickness
assembly = assembly.translate((0, 0, -base_thickness))

# Export to STL
assembly.val().exportStl("MCTS.stl")