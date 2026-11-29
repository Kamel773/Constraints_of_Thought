import cadquery as cq

# Step 1: Create the base rectangle and extrude
length = 1.5
width = 0.75
base_thickness = 0.034954

base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(base_thickness)
)

# Step 2: Small columns dimensions
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Calculate X positions for columns (symmetrical at each end)
col_x_offset = (length / 2) - (col_length / 2) - margin
col_y = 0  # Centered along Y

# Create first column at one end
col1 = (
    cq.Workplane("XY")
    .center(col_x_offset, 0)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Create second column at the opposite end
col2 = (
    cq.Workplane("XY")
    .center(-col_x_offset, 0)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine base and columns
assembly = base.union(col1).union(col2)

# Step 3: Translate so that bottom of columns aligns with bottom of base
# Columns start on top of the base, so need to move assembly down by column height
final_result = assembly.translate((0, 0, -col_height))

# Export to STL
final_result.val().exportStl("CoT.stl")
