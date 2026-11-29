from cadquery import cq


def create_upside_down_table():
    # Create a new CadQuery assembly
    assembly = cq.Assembly()

    # Define the dimensions of the upright columns and the horizontal section
    column_length = 0.05  # meters
    column_width =0.35 # meters
    horizontal_length = 1.175 # meters
    horizontal_width =0.3  # meters (slightly smaller than column width)
    column_height = 0.725 # meters
    horizontal_height = 0.025  # meters

    # Sketch the U-shaped object
    upright_column1 = cq.Workplane("XY").rect(column_length, column_width).extrude(column_height)
    upright_column2 = cq.Workplane("XY").rect(column_length, column_width).extrude(column_height)
    horizontal_section = cq.Workplane("XY").rect(horizontal_length, horizontal_width).extrude(horizontal_height)

    # Assemble the U-shaped object
    assembly.add(upright_column1, name="column1")
    assembly.add(upright_column2, name="column2")
    assembly.add(horizontal_section, name="horizontal")

    # Position the upright columns and the horizontal section to form the U-shape
    assembly.component("column1").move(cq.Vector(-horizontal_length/2 + column_length/2, 0, column_height))
    assembly.component("column2").move(cq.Vector(horizontal_length/2 - column_length/2, 0, column_height))
    assembly.component("horizontal").move(cq.Vector(0, -horizontal_width/2, 0))

    # Create the upside-down table by combining the U-shaped object
    upside_down_table = assembly.combine()

    return upside_down_table

# Create the upside-down table and export it as an STL file
upside_down_table = create_upside_down_table()
result = upside_down_table.val().exportStl("CoT_RS.stl")