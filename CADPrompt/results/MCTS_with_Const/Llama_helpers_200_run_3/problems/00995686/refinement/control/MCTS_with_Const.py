import cadquery as cq

def create_open_pipe():
    # Create a hollow cylinder with an outer diameter of 0.72675 units and a wall thickness of 0.049281 units
    outer_radius = 0.363375
    inner_radius = outer_radius - 0.049281
    cylinder = cq.Workplane('XY').cylinder(outer_radius, 0.75)
    inner_cylinder = cq.Workplane('XY').cylinder(inner_radius, 0.75)
    hollow_cylinder = cylinder.cut(inner_cylinder)
    
    # Cut out a sector of the hollow cylinder by removing a box-shaped section
    box = cq.Workplane('XY').rect(0.72675, 0.72675).extrude(0.75)
    box_located = box.translate((0.3513375, 0, 0))
    cut_cylinder = hollow_cylinder.cut(box_located)
    
    # Fillet the edges of the cut sector to smooth the transition
    filleted_cut = cut_cylinder.edges().fillet(0.01)
    
    return filleted_cut

result = create_open_pipe()
result.val().exportStl("MCTS_with_Const.stl")