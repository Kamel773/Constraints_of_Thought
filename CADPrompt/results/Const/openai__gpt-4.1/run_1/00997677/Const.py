import cadquery as cq

# Parameters
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

column_length = 0.35911
column_width = 0.581568
column_height = 0.699153
column_margin = 0.055864

# Step 1 & 2: Create the base (tabletop)
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Step 3: Column rectangle size is defined above

# Step 4 & 5: Position the columns symmetrically at each end, centered along width
# First column: at one end
col1_x = -base_length/2 + column_margin + column_length/2
col1_y = 0  # Centered along width

# Second column: at the opposite end
col2_x = base_length/2 - column_margin - column_length/2
col2_y = 0  # Centered along width

# Step 6: Extrude both columns upward from the top of the base
columns = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .center(col1_x, col1_y)
    .rect(column_length, column_width)
    .extrude(column_height)
    .workplane(offset=0)  # Reset to the same offset
    .center(col2_x - col1_x, 0)
    .rect(column_length, column_width)
    .extrude(column_height)
)

# Step 7: Combine and translate the whole assembly so the bottom of the columns and base are at Z=0
assembly = base.union(columns)

# After extrusion, the lowest Z is at Z=0 (base bottom), but columns start at base_thickness and extrude upwards.
# So, the bottom of the columns is at Z=base_thickness. To align the bottom of the columns with the bottom of the base, translate down by base_thickness.
assembly = assembly.translate((0, 0, -base_thickness))

# Export
assembly.val().exportStl("Const.stl")