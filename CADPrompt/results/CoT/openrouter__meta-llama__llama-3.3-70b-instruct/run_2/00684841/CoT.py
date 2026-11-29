from cadquery import cq

def create_curved_object():
    # Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane
    s1 = cq.Sketch('XZ')
    s1.arc((0, 0), 0.18, 0, 90)
    s1 = s1.close()
    
    # Extrude the sketch along a path defined by a rectangle with dimensions 0.0075 by 0.750037 units, centered at (-0.00375, 0) on the XY plane
    r1 = cq.Workplane('XY').rect(0.0075, 0.750037).extrude(s1, both=True)
    
    # Create a sketch of another sector, centered at the same point, but with a marginally smaller radius of 0.18 units
    s2 = cq.Sketch('XZ')
    s2.arc((0, 0), 0.179, 0, 90)
    s2 = s2.close()
    
    # Negatively extrude through the original object to cut out the inside
    r2 = r1.cut(r1.faces().extrude(s2, both=True))
    
    # Adjust the final object's position by translating it to (0.180047, -0.375015, 0) and rotating it 180 degrees around the Z-axis
    result = r2.translate((0.180047, -0.375015, 0)).rotate((0, 0, 1), 180)
    return result

result = create_curved_object()
result.val().exportStl('CoT.stl')