from cadquery import cq

def create_model():
    # Create a hexagon with 6 sides and a side length of 1.47802 units
    hexagon = (cq.Workplane("XY")
                 .polygon(6, 1.47802)
                 .extrude(0.5))
    # Create a cylinder with a diameter of 1.2 units and a height of 0.25 units
    cylinder = (cq.Workplane("XY")
                 .circle(0.6)
                 .extrude(0.25))
    # Place the cylinder on top of the hexagon and ensure that the cylinder is extruded to half the height of the hexagon
    model = (hexagon
             .union(cylinder.translate((0, 0, 0.25))))
    return model

result = create_model()
print(result.val().exportStl("CoT.stl"))