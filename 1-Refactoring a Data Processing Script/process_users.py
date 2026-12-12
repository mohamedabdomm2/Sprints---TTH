# Incoming batch data from the upstream pipeline
user_list = [84920,84921,84925,"N/A",84930,84933,"NULL",84942,84944,84951,84960,84963,"ERROR_READ",84972,"STOP",84980,84985,84992,84999,85002]

# OmniCore Systems - Ingestion Pipeline (v0.2-beta)
# Author: Muhammed (Data Intern)
# Converts a single user_id to an integer and routes it to the appropriate ML dataset node.
# Uses the modulus operator (% 2 == 0) to check if the remainder after dividing by 2 is zero (even vs. odd),
# and catches ValueError exceptions so invalid string values return False without crashing the pipeline.
# process_id function handles incoming user IDs and routes them to the appropriate ML dataset nodes based on their parity (even or odd).
# It also includes error handling for non-integer values and a stop condition for the pipeline.

def process_id(user_id):  
    try:   
        # Convert to integer 
        id_as_num = int(user_id)
            
        # Determine if the ID is even or odd for ML Node routing
        if id_as_num % 2 == 0:
            # Logic for processing Even IDs
            print("Processing Even ID")
            print("Establishing secure connection to ML Node A...")
            print("Validating user metrics...")
            print(f"Saving user ID {id_as_num} to Node A.")
            return True
        else:
            # Logic for processing Odd IDs
            print("Processing Odd ID")
            print("Establishing secure connection to ML Node B...")
            print("Validating user metrics...")
            print(f"Saving user ID {id_as_num} to Node B.")
            return True
    except ValueError:
        print("Invalid ID format")
        return False
    
# Iterates through the incoming batch of user_list IDs for processing.
# Uses 'break' to immediately exit the loop when the 'STOP' signal is reached,
# and uses 'continue' to skip the rest of the current iteration whenever process_id() returns False on bad data.
print("Initializing OmniCore ML Data Ingestion...")
for current_id in user_list:
    print("Starting processing user ID:", current_id)
    # Check for stop condition
    if current_id == 'STOP':
        print("STOP keyword found. Shutting down pipeline.")
        break

    if not process_id(current_id):
        print("Skipping to the next user ID due to error.")
        print("========================================")
        continue
    else:
        print("Finished processing user ID:", current_id)
        print("========================================")
