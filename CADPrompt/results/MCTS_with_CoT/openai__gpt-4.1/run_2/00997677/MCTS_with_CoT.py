import cadquery as cq

# Tabletop base dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

# Column (leg) dimensions
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153

# Margin from tabletop edge to column footprint
margin = 0.055864

# Create the tabletop base
base = cq.Workplane('XY').rect(base_length, base_width).extrude(base_thickness)

# Y positions for two columns: both are symmetric at each end
col_y = 0  # Both columns are centered in Y
# X positions for the columns
col_x1 = -(base_length/2) + margin + col_length/2
col_x2 =  (base_length/2) - margin - col_length/2

# Z position for columns so that their base aligns with the bottom of the base (i.e., columns hang down)
col_z = -col_height

# Add first column
result = base.faces('>Z').workplane()
result = result.transformed(offset=(col_x1, 0, 0)).rect(col_length, col_width).extrude(col_height, both=False, taper=0)
# Add second column
result = result.faces('>Z').workplane()
result = result.transformed(offset=(col_x2 - col_x1, 0, 0)).rect(col_length, col_width).extrude(col_height, both=False, taper=0)

# Move assembly so that the base of the columns aligns with the bottom of the tabletop base
result = result.translate((0, 0, col_height))

result.val().exportStl("MCTS_with_CoT.stl")