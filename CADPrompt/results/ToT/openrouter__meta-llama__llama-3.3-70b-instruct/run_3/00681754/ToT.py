from cadquery import cq

def create_3d_object():
    # Create a sketch of the rectangle
    rect = cq.Workplane("XY").rect(1.09115, 1.5)
    
    # Extrude the rectangle to form the block
    block = rect.extrude(0.361568)
    
    # Create a sketch of the circle on the top face of the block
    circle = cq.Workplane("XY").circle(0.427203 / 2).extrude(0.271176)
    
    # Combine the block and the cylinder
    obj = block.union(circle)
    
    # Export the object as an STL file
    obj.val().exportStl("ToT.stl")

create_3d_object()