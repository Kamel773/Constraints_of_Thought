import cadquery as cq

def create_ctp():
    # Create a new workplane
    wp = cq.Workplane('XY')
    
    # Create the base rectangle
    base = wp.rect(1.30586, 0.616516)
    
    # Create the first wire
    wire1 = cq.Workplane('XY').moveTo(0, 0.616516).lineTo(1.30586 / 2, 1.25576).lineTo(1.30586, 0.616516).close()
    
    # Create the second wire
    wire2 = cq.Workplane('XY').moveTo(0, 0).lineTo(0.019678, 0.101205).lineTo(0, 0).close()
    
    # Create the third wire
    wire3 = cq.Workplane('XY').moveTo(1.30586, 0).lineTo(1.30586 - 0.019678, 0.101205).lineTo(1.30586, 0).close()
    
    # Add the wires to the base
    result = base.faces('>Z').wires().add(wire1).add(wire2).add(wire3)
    
    # Extrude, rotate, and translate the result
    result = result.extrude(0.023051).rotate((0, 0, 0), (0, 0, 1), -90).translate((0.605354, -0.75, 0))
    
    # Export the result as an STL file
    result.val().exportStl('CTP.stl')
    
create_ctp()