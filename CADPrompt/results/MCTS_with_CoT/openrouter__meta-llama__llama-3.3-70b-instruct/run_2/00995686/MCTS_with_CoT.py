import cadquery as cq
# Create a hollow cylinder
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
result = (cq.Workplane('XY').circle(outer_diameter / 2).extrude(width) - cq.Workplane('XY').circle(inner_diameter / 2).extrude(width))
# Cut out a sector of the hollow cylinder by removing a box-shaped section
box_width = width
box_height = outer_diameter
box_depth = outer_diameter
result = result.cut(cq.Workplane('XY').rect(box_width, box_depth).extrude(box_height).translate((0, -box_depth / 2, 0)))
# Refine the cut section of the pipe to create a smooth edge by filleting the intersection area
fillet_radius = 0.001
try:
    result = result.edges('|Z').fillet(fillet_radius)
except Exception as e:
    print(f'Error occurred during fillet operation: {str(e)}')
# Add a chamfer to the cut edge of the pipe to simulate a realistic weld joint
chamfer_distance = 0.01
try:
    result = result.edges('|Z').chamfer(chamfer_distance)
except Exception as e:
    print(f'Error occurred during chamfer operation: {str(e)}')
# Export the final solid using .val().exportStl()
result.val().exportStl("MCTS_with_CoT.stl")