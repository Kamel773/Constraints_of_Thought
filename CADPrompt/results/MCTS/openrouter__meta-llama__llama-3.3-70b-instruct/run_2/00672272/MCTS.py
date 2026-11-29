from cadquery import cq

def create_object():
    # Step 1: Sketch a long rectangle with a length of 0.647727 units and a width of 0.051136 units as the base of the object.
    rect = cq.Workplane("XY").rect(0.647727, 0.051136)
    
    # Step 2: Extrude the rectangular base to a height of 0.025568 units to create the main body of the object.
    body = rect.extrude(0.025568)
    
    # Step 3: Sketch two small squares, each with a side length of 0.051136 units and 0.040483 units, on the center of the rectangle's shorter edges, symmetrically positioned.
    sq1 = cq.Workplane("XY").rect(0.040483, 0.051136).extrude(0.008523)
    sq2 = cq.Workplane("XY").rect(0.040483, 0.051136).extrude(0.008523)
    
    # Position the small squares symmetrically on the center of the rectangle's shorter edges
    sq1 = sq1.translate((0.647727/2 - 0.040483/2, 0, 0))
    sq2 = sq2.translate((-(0.647727/2 - 0.040483/2), 0, 0))
    
    # Step 4: Combine the body and the small squares to complete the object
    obj = body.union(sq1).union(sq2)
    
    return obj

obj = create_object()
result = obj.val()
result.exportStl("MCTS.stl")