from cadquery import Assembly, Workplane

# Create a new CADQuery assembly
assembly = Assembly()

# Create a workplane for sketching
wp = Workplane('XY').rect(0.448905, 0.75)

# Create two symmetrical rectangular holes within the rectangle
holes1 = Workplane('XY').rect(0.328467, 0.229927).translate((-0.060, 0)).fillet(0.01)
holes2 = Workplane('XY').rect(0.328467, 0.229927).translate((0.060, 0)).fillet(0.01)

# Subtract the holes from the rectangle
result = wp.cut(holes1.val()).cut(holes2.val())

# Extrude the sketch to a depth of 0.136861 units
extruded_result = result.extrude(-0.136861)

# Save the output as an STL file
extruded_result.val().exportStl('ToT.stl')