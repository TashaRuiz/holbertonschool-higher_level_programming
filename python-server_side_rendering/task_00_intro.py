import os


def generate_invitations(template, attendees):
    # Check input types
    if not isinstance(template, str):
        print("Error: template must be a string")
        return
    if not isinstance(attendees, list) or not all(isinstance(a, dict) for a in attendees):
        print("Error: attendees must be a list of dictionaries")
        return

    # Handle empty template
    if not template.strip():
        print("Template is empty, no output files generated.")
        return

    # Handle empty attendees list
    if not attendees:
        print("No data provided, no output files generated.")
        return

    # Process each attendee
    for index, attendee in enumerate(attendees, start=1):
        invitation = template

        # Replace placeholders, using "N/A" for missing or None values
        for key in ["name", "event_title", "event_date", "event_location"]:
            value = attendee.get(key)
            if value is None:
                value = "N/A"
            invitation = invitation.replace(f"{{{key}}}", str(value))

        output_filename = f"output_{index}.txt"

        try:
            with open(output_filename, "w") as file:
                file.write(invitation)
        except Exception as e:
            print(f"Error writing to {output_filename}: {e}")
