from cadquery import cq

# Create a new CADQuery script
result = cq.Workplane("XY").moveTo(0, 0).circle(0.489821).moveTo(0.260308, 0).circle(0.489821)

# Create smaller circles for cutouts
result = result.moveTo(0, 0).circle(0.319623).moveTo(0.260308, 0).circle(0.319623)

# Extrude the shape to create a 3D object and export to STL
result = result.extrude(0.006808).val().exportStl("ToT.stl")