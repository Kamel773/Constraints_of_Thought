import cadquery as cq

# Base rectangle dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

# Column (small rectangle) dimensions
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Calculate Y offset for columns (centered)
col_y_offset = (base_width - col_width)/2
# X positions for columns, margin from each end
col1_x = -base_length/2 + margin + col_length/2
col2_x = base_length/2 - margin - col_length/2
col_y = -base_width/2 + col_y_offset + col_width/2

# Create base
result = cq.Workplane("XY").rect(base_length, base_width).extrude(base_thickness)

# Add first column at left end
result = result.faces(">Z").workplane().transformed(offset=(col1_x, 0)).rect(col_length, col_width).extrude(col_height)
# Add second column at right end
result = result.faces("<Z").workplane(origin=(col2_x, 0, base_thickness)).rect(col_length, col_width).extrude(col_height)

# Move assembly so the base of the columns aligns with the bottom of the base
result = result.translate((0, 0, -base_thickness))

result.val().exportStl("MCTS_with_CoT.stl")