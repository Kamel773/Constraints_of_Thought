from cadquery import cq

def create_box():
    # Sketch a rectangle with dimensions 0.70588 units by 0.40809 units to serve as the base of the box.
    box = cq.Workplane("XY").rect(0.70588, 0.40809)
    
    # Extrude the sketch to a height of 0.22059 units to create the box.
    box = box.extrude(0.22059)
    
    # Apply a fillet with a radius of 0.08 units to the vertical edges of the box to round them.
    box = box.fillet(0.08)
    
    # Translate the rounded box so that its base is centered at the origin.
    box = box.translate((-(0.70588/2), -(0.40809/2), 0))
    
    return box

result = create_box()
result.val().exportStl("MCTS.stl")