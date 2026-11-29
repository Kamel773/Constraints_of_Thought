import cadquery as cq

def create_open_pipe():
    # Create a hollow cylinder with an outer diameter of 0.702675 units and a wall thickness of 0.049281 units
    cylinder = cq.Workplane('XY').cylinder(0.3513375, 0.75)
    hollow_cylinder = cylinder.faces('>Z').fillet(0.049281 / 2)
    
    # Cut out a sector of the hollow cylinder by removing a box-shaped section
    box = cq.Workplane('XY').rect(0.702675, 0.702675).extrude(0.75)
    cut_cylinder = hollow_cylinder.cut(box)
    
    # Fillet the edges of the cut sector to smooth the transition
    filleted_cut = cut_cylinder.edges().fillet(0.01)
    
    return filleted_cut

result = create_open_pipe()
result.val().exportStl("MCTS_with_Const.stl")