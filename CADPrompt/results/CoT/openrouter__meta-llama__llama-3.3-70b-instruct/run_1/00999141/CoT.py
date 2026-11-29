from cadquery import cq

def create_trapezoid_plate():
    # Create a new CadQuery assembly
    trapezoid_plate = cq.Workplane('XY').pushPoints([(0.314051, -0.361, 0), (0.314051, 0.361, 0), (-0.157, 0.722001, 0), (-0.157 - 0.009237, 0, 0)])
    # Draw the trapezium
    trapezoid_plate = trapezoid_plate.polyline([(0.314051, -0.361, 0), (0.314051, 0.361, 0), (-0.157, 0.722001, 0), (-0.157 - 0.009237, 0, 0), (0.314051, -0.361, 0)])
    # Close the trapezium and extrude it
    trapezoid_plate = trapezoid_plate.close().extrude(0.011084)
    # Translate the extruded shape slightly to the left
    trapezoid_plate = trapezoid_plate.translate((-.018474,0,0))
    return trapezoid_plate

t = create_trapezoid_plate()
t.val().exportStl("CoT.stl")