from cadquery import cq

def create_model():
    # Create the rectangular block
    block = cq.Workplane('XY').rect(0.5, 0.5).extrude(0.633333)
    
    # Create the cylinder
    cylinder = cq.Workplane('XY').circle(0.158333).extrude(0.116667)
    
    # Hollow out a portion from the bottom of the rectangle
    cavity = cq.Workplane('XY').rect(0.411666, 0.411666).extrude(0.533333)
    
    # Assemble the model
    model = block.faces('>Z').union(cylinder)
    model = model.faces('<Z').cut(cavity.translate((0, 0, -0.05)))
    
    # Translate the entire model
    model = model.translate((0, 0, -0.633333))
    
    return model

model = create_model()
result = model.val().exportStl("CoT.stl")