
from cadquery import cq

# Create a new CadQuery assembly
result = cq

# Create a sketch of a rectangle
rect = (cq.Workplane('XY')
        .rect(0.399631, 0.091591)
        .extrude(0.1))

# Create a semi-hexagonal section
semi_hex = (cq.Workplane('XY')
              .moveTo(0, 0)
              .lineTo(0.188808/2, 0)
              .lineTo(0.188808/2 + 0.094404, 0.086202)
              .lineTo(0.188808/2, 0.172404)
              .lineTo(0, 0.086202)
              .close()
              .extrude(0.1))

# Attach the semi-hexagonal section to the longer edge of the rectangle
combined = (rect
            .edges('|X').fillet(0.01)
            .edges('>Y').fillet(0.01)
            .edges('<Y').fillet(0.01))

# Calculate 2/3rd of the rectangle's length
length = 0.399631 * 2 / 3

# Create the final sketch by attaching the semi-hexagonal section
# to the rectangle and then trimming the excess
final_sketch = (cq.Workplane('XY')
                .add(rect)
                .add(semi_hex.translate((length, 0)))
                .cut(cq.Workplane('XY').rect(0.399631, 0.091591).translate((length, 0))))

# Extrude the combined sketch to form the 3D object
obj = final_sketch

# Save the object as an STL file
obj.val().exportStl('CoT_RS.stl')