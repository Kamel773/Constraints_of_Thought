from cadquery import cq

cq.Workplane("XY").rect(0.051687, 0.120604).extrude(0.75).val().exportStl("ToT.stl")
# Note: The isosceles trapezium was not included in this code as it's not clear how it should be connected to the rectangle. The provided code creates a simple rectangular object.