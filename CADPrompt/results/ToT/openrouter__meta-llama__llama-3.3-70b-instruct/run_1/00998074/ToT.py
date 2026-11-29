from cadquery import cq

def create_thermometer():
    # Create a new CAD query object
    result = cq.Workplane('XY').circle(0.179218, forConstruction=True)
    result = result.circle(0.179218).extrude(0.029536)
    result = result.faces('>Z').workplane().rect(0.592709, 0.192347, forConstruction=True)
    result = result.rect(0.592709, 0.192347).extrude(7 * 0.592709 -0.02193)
    result = result.faces('>Z').workplane().circle(0.0261835, forConstruction=True)
    result = result.circle(0.0261835).cutThruAll()
    result = result.translate((0, 0.048552,4.0955))
    return result.val()

# Export the CAD model to an STL file
create_thermometer().exportStl("ToT.stl")