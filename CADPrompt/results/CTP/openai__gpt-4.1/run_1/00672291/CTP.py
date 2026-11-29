import cadquery as cq

# Parameters
def main():
    main_length = 0.75
    main_width = 0.015
    main_height = 0.3
    ext_width = 0.15
    ext_height = main_width

    # Start workplane
    wp = cq.Workplane('YZ')

    # Draw main rectangle
    wp = wp.rect(main_width, main_height)
    
    # Move to extension location and draw extension rectangle
    wp = wp.moveTo(ext_width/2, ext_height/2).rect(ext_width, ext_height)
    
    # Combine all profiles (main + extension) and extrude
    result = wp.extrude(main_length, both=False)

    # Export to STL
    result.val().exportStl('CTP.stl')

if __name__ == "__main__":
    main()