#!/usr/bin/env python
"""main.py: Runs a sync to pull IncidentIQ information into a user 
   configured database

This execution script implements a ThreadPoolExecutor to spawn a
configurable number of worker threads which make API calls to
the IncidentIQ API. Inventory data recieved from the IncidentIQ
API is inserted into the configured database via SqlAlchemy ORM mappings.    
"""

 "Alec Bailey"
"GPL-3.0"
 "1.0.0"
 "Alec Bailey"
 "alecj.bailey@gmail.com"
 "Development"


# Dynamically create ORM mapped classes and tables from the existing
# custom fields for individual types in IncidentIQ.
     'UserId'
     'AssetId'
     'TicketId'

# One unit of work, executed by a thread. Creates a session and preforms a web
# request to the IncidentIQ API. Inserts the returned elements into the
# appropriate database table, and commits the changes.

        # Retrieve an entire API Page worth of objects
        # Add each object to the session and commit it

    #TODO: kill parent on error
        "A pyodbc occured in a thread "
        "A non pyodbc error occured - refer to documenation"

# Sync all of a specified type into the database

    # Retrieve the number of pages the passed type has in IncidentIQ

    # Create a thread pool with config.THREADS number of threads. This calls __sync_object
    # for each page of the API we wish to request, from page 0 to num_pages. Each thread
    # is responsible for adding exactly one page of the API response (by default 1000 objects)
    # to it's session and commiting the data to the database. Threads then exit, making room
    # for another thread to fetch and operate on the next page for as many pages as are present
    
            0

'__main__'
    
    # Drop all tables to pull fresh data
    
    # Generate database schema from SqlAlchemy

    # Execute the sync for all types

    # Useful for testing without threading issues
    #num_pages = Asset.get_num_pages()
    #for i in range(0, 1):
    #    __sync_object(Asset, i)

    "Execution took --- %s seconds ---"  
