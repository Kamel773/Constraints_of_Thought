from cadquery import cq


def create_object():
    # Step 1: Sketch an isosceles triangle with a base length of1.19143 units and a height of0.85714units
    s = cq.Sketch()
    s.segment((0, 0), (1.19143 / 2, 0))
    s.segment((1.19143 /2, 0), (1.19143/ 2, 0.85714))
    s.segment((1.19143/ 2, 0.85714), (-1.19143/ 2, 0.85714))
    s.segment((-1.19143/ 2, 0.85714), (-1.19143 / 2, 0))
    s.segment((-1.19143 / 2, 0), (0, 0))
    
    # Round the edges of the two bottom corners of the triangle
    s.arc((1.19143/ 2 - 0.214604 / 2, 0), 0.214604 / 2, 180, 270)
    s.arc((-1.19143/ 2 + 0.214604 / 2, 0), 0.214604 / 2, 0, 90)
    
    # Cut off the top corner of the triangle with a straight line to create a flat edge
    s.segment((1.19143/ 2, 0.85714), (-1.19143/ 2, 0.85714))
    
    # Step 2: Sketch small circular holes near each corner of the triangle with a diameter of 0.094286 units
    s.circle((1.19143/ 2 - 0.094286 / 2, 0.094286/ 2), 0.094286)
    s.circle((-1.19143/ 2 + 0.094286 / 2, 0.094286/ 2), 0.094286)
    
    # Step 3: Extrude the finalized 2D sketch to a height of 085714 units to form the 3D object
    result = s.extrude(0.085714)
    
    # Step 4: Cut a rectangular section from the top flat edge and a cylindrical hole near the base center
    result = result.faces('>Z').rect(0.5, 0.2, (0, 0)).cutThruAll()
    result = result.faces('<Z').circle(0.1).cutThruAll()
    
    # Rotate and translate the final object to align and position it as required
    result = result.rotate((0, 0, 0), (0, 0, 1),45).translate((1, 1, 1))
    
    return result

result = create_object()
print(result.val().exportStl('MCTS.stl'))