from cadquery import cq


def create_upside_down_table():
    # Create a new CadQuery assembly
    table = cq.Compound()
    
    # Define the dimensions for the upright columns and the horizontal section
    column_length = 0.05  # meters
    column_width = 0.35  # meters
    horizontal_length = 1.175  # meters
    horizontal_width = 0.3  # meters (slightly smaller than column width)
    column_height = 0.725  # meters
    horizontal_height = 0.025  # meters
    
    # Sketch the U-shaped object
    sketch = (cq.Sketch()
             .rect(column_length, column_width)
             .translate((0, column_width / 2))
             .add(cq.Sketch()
                  .rect(horizontal_length, horizontal_width)
                  .translate((column_length / 2, (column_width - horizontal_width) / 2))
               ).add(cq.Sketch()
                  .rect(column_length, column_width)
                  .translate((column_length + horizontal_length - column_length / 2, column_width / 2))
               )
           )
    
    # Extrude the sketch to create the upright columns
    columns = sketch.extrude(column_height).translate((0, 0, column_height))
    
    # Extrude the sketch to create the horizontal section
    horizontal_section = sketch.extrude(horizontal_height)
    
    # Add the columns and horizontal section to the compound
    table = columns.union(horizontal_section)
    
    # Return the assembly
    return table

# Create the upside-down table and export it as an STL file
result = create_upside_down_table()
result.val().exportStl("CoT.stl")
