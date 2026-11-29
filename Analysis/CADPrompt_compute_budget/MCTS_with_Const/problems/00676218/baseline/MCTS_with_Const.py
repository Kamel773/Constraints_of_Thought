import cadquery as cq

# Define base square dimensions
base_length = 1.5
base_width = 1.5
base_height = 0.023438

# Define top square margin and height
margin = 0.05625

top_length = base_length - 2 * margin

top_width = base_width - 2 * margin

top_height = base_height

# Create the base square solid
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

# Create the smaller square on top, centered
result = result.workplane(offset=base_height).rect(top_length, top_width).extrude(top_height)

result.val().exportStl("MCTS_with_Const.stl")