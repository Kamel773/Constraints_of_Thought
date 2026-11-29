import cadquery as cq

# Step 1: Create the base rectangle and extrude
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Step 2: Define column parameters
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Calculate positions for columns (centered on Y, offset on X)
x_offset = (base_length / 2) - (col_length / 2) - margin
y_offset = 0  # Centered along Y

# Step 3: Create the two columns, one at each end
col1 = (
    cq.Workplane("XY")
    .center(-x_offset, y_offset)
    .rect(col_length, col_width)
    .extrude(col_height)
)
col2 = (
    cq.Workplane("XY")
    .center(x_offset, y_offset)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Step 4: Combine the base and columns
assembly = base.union(col1).union(col2)

# Step 5: Translate so that the base of the columns aligns with the bottom of the base
# The columns were extruded from Z=0; the base is from Z=0 to Z=base_thickness.
# So, translate everything down by base_thickness so that the column bases are flush with Z=0.
assembly = assembly.translate((0, 0, -base_thickness))

# Step 6: Export to STL
assembly.val().exportStl("CoT_RS.stl")
