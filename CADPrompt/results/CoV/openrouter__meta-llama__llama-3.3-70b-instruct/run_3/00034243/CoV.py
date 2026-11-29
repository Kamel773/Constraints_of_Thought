import cadquery as cq

diameter = 0.75
height = 0.1
hole_diameter = 0.0562
offset_distance = diameter / 2 - hole_diameter / 2 - 0.041187

main_cylinder = cq.Workplane("XY").cylinder(diameter, height)
holes = [
    main_cylinder.faces("<Z").hole(hole_diameter, height),
    main_cylinder.faces("<Z").hole(hole_diameter, height).translate((-offset_distance, -offset_distance, 0)),
    main_cylinder.faces("<Z").hole(hole_diameter, height).translate((offset_distance, -offset_distance, 0)),
    main_cylinder.faces("<Z").hole(hole_diameter, height).translate((-offset_distance, offset_distance, 0)),
    main_cylinder.faces("<Z").hole(hole_diameter, height).translate((offset_distance, offset_distance, 0))
]
result = main_cylinder
for hole in holes:
    result = result.union(hole)
result = result.rotate((0, 0, 1), (0, 0, 0), 45).rotate((0, 1, 0), (0, 0, 0),90).translate((0, 0, -0.05))
result.val().exportStl("CoV.stl")