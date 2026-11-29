from cadquery import cq

def create_desk():
    # Step 1: Sketch the table surface with a rectangle of length 1.5 units and width 0.32143 units.
    table_surface = cq.Workplane("XY").rect(1.5, 0.32143)
    
    # Step 2: Extrude the table surface sketch to a height of 0.064286 units to create the table top.
    table_top = table_surface.extrude(0.064286)
    
    # Step 3: Sketch the leg shape with a rectangle of length 0.064286 units and width 0.32143 units, to be used for extruding the table legs.
    leg_shape = cq.Workplane("XY").rect(0.064286, 0.32143)
    
    # Create the legs by extruding the leg shape to a height of 0.47129 units
    leg = leg_shape.extrude(0.47129)
    
    # Position one leg on the left side and the other on the right side of the table
    leg1 = leg.translate(((-1.5 + 0.064286 + (1.5 - 2*0.064286)/3)/2, 0, 0))
    leg2 = leg.translate(((1.5 - 0.064286 - (1.5 - 2*0.064286)/3)/2, 0, 0))
    
    # Combine the table top and the legs to create the final desk
    desk = table_top.union(leg1).union(leg2)
    
    return desk

desk = create_desk()
result = desk.val().exportStl("MCTS.stl")