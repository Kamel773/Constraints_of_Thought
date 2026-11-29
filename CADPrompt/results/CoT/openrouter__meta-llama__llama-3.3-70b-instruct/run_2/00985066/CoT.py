from cadquery import cq

def create_upside_down_table():
    # Create a new CadQuery assembly
    assembly = cq.Assembly()

    # Create the U-shaped sketch
    sketch = (cq.Sketch()
               .rect(0.35,0.725, tag="column1")
               .translate((0.35/2+ 1.175/2, 0))
               .rect(0.35,0.725, tag="column2")
               .translate((-(0.35/2 + 1.175/2), 0))
               .rect(1.175,025, tag="base")
               )

    # Extrude the sketch to create the 3D object
    column1 = (cq.Workplane("XY")
                .placeSketch(sketch, (-(0.35/2 + 1.175/2), 0))
                .extrude(0.725)
                )

    column2 = (cq.Workplane("XY")
                .placeSketch(sketch, ((0.35/2 + 1.175/2), 0))
                .extrude(0.725)
                )

    base = (cq.Workplane("XY")
             .placeSketch(sketch, (0, 0))
             .extrude(0.025)
             )

    # Add the columns and base to the assembly
    assembly.add(column1)
    assembly.add(column2)
    assembly.add(base)

    # Return the assembly
    return assembly

# Create the upside-down table and export it to an STL file
result = create_upside_down_table().val().exportStl("CoT.stl")