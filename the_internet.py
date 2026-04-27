def print_dictionary(actual_dictionary):
    """
    Function not required: Just for fun really
   
    parameters: actual_dictionary: The dictionary (servers) thats passed to each respective function 
    return: none

    print_dictionary () has only function; print out the dictionary this is primarily used to testing purposes
    and see how the dictionary looks
    """
    print(actual_dictionary)


def display_commands():
    """
   Function not required: Just for fun really

    parameters: None
    return: None

    display_commands() has only function; print out the 7 avalible user commands. I added a few more on 
    This function function similarly to entering 'help' in an actual terminal, a actual terminal will output hundreads of lines this function outputs 9 lines
    """
    print('create-server [server_name] [ip_v4_address]: Creates a server with a IPV4 address\n\ncreate-connection [server_1] [server_2] [connect_time]: Connections two servers together, be sure to include a time\n\nset-server [server_name or ip_v4_address]: Sets server\n\nping [server_name or ip_v4_address]: Will calculate the time taken from one server to another\n\ntraceroute [server_name or ip_v4_address]: Will trace through the connections\n\nip-config: Will show current server\n\ndisplay-servers: Will show all the servers and their respective connections\n\nhelp: Will display all possible user commands\n\ndictionary: Will display the dictionary')


def validate_ipv4(input_with_ipv4):
    """
    parameters: input_with_ipv4: Input from user_commands_input()
    return: True if IPV4 is valid and False is IPV4 is invalid 

    validate_ipv4() will take input from user_commands_input() and validateed if the IPV4 has 4 parts
    and if the all digits within the IP are within 0 to 255
    """
    ipv4_split = input_with_ipv4.split('.')
    
    # Valid IPV4: 123.123.123.123
    # Not Valid IPV4: 123.123.123 
    if len(ipv4_split) != 4:
        return False # Not Valid

    for i in ipv4_split:
        for j in i:
            if j not in '0123456789':  # all base 10 combinations
                return False  # Not valid IP
        
        # Cast string as a int then check weather each element is bewteen 0 and 255
        ipv4_int = int(i)
        if ipv4_int < 0 or ipv4_int > 255:
            return False  # Not valid IP

    return True  # Valid IP


def create_server(servers, server_name, server_ip):
    """
    parameters:
    servers- Dictionary where all servers, IPV4, connections are stored
    server_name- The server name that is inputted in user_command_input()
    server_ip- The server IPV4 that is inputted in user_command_input()

    return: Invalid IP, IP that already exist, Server that already exist

    create_server() will take input from the user_command_input() can enter
    and place it in correct spot in the servers dictionary
    """
    
    
    if not validate_ipv4(server_ip):
        print(f"Error: Invalid IP address {server_ip}.")
        return
    
    if server_ip in servers:
        print(f"ERROR: IPV4 {server_ip} already exists")
        return


    if server_name in servers:
        print(f"ERROR: Server name {server_name} already exists.")
        return
    
    # Connections remains empty until create-connection command is run on it 
    servers[server_name] = {"ip": server_ip, "connections": {}} 
    print(f"Success: A server with name {server_name} was created at ip {server_ip}")


def create_connection(servers, server_1, server_2, connect_time):
    """
    parameters:
    servers- Dictionary where all servers, IPV4, connections are stored
    server_1- First Server that the user wants to connect to
    server_2- Second server that the user wants to connect to
    connect_time- The ammount of time it took both servers to connect

    return: one or both servers not found, servers are connected

    create_connection() Will access ths servers dictionary and if a connection is made
    then it'll be inputted into the connections dictionary
    """
    if server_1 not in servers or server_2 not in servers:
        print("Error: One or both servers not found.")
        return
    
    if server_2 in servers[server_1]["connections"]:
        print(f"Error: {server_1} and {server_2} are already connected.")
        return
    
    # This is where items are added into the connections dictionary
    servers[server_1]["connections"][server_2] = connect_time
    servers[server_2]["connections"][server_1] = connect_time
    print(f"Success: A server with name {server_1} is now connected to {server_2}")


def set_server(servers, server_name_or_ip, current_server):
    """
    parameters: 
    servers- Dictionary where all servers, IPV4, connections are stored
    server_name_or_ip- What the user chose, server_name or IP
    current_server- The current server thats chosen
    
    return: current_server

    set_server() Will take input from the user_command_input() then will set that IP or Server name to the current_server
    """
    for server_name in servers:
        if server_name == server_name_or_ip or servers[server_name]["ip"] == server_name_or_ip:
            current_server = server_name
            print(f"Server {server_name} selected.")
            return current_server

    print(f"ERROR: Server or IP {server_name_or_ip} not found.")
    return current_server


def display_servers(servers):
    """
    parameters: 
    servers- Dictionary where all servers, IPV4, connections are stored

    returns: the global view of the servers i.e. displays all the servers and their respective connections

    display_servers() displays all the servers and connections if they exist. The display is like a 'global view' 
    """
    # loop thru servers
    for server_name in servers:
        details = servers[server_name]
        # Server name
        print(f"{server_name}\t{details['ip']}")

         # loop thru connections key
        for conn_name in details["connections"]:
            conn_time = details["connections"][conn_name]
            # Servers displayed
            print(f"\t{conn_name}\t{servers[conn_name]['ip']}\t{conn_time}")


def ip_config(servers, current_server):
    """
    parameters:
    servers- Dictionary where all servers, IPV4, connections are stored
    current_server- the current server that is chosen by the user

    ip_config() is kind of similar to using 'pwd' in terminal. ip-config will only show the selected server in this simulation of the internet 
    """
    if current_server:
        print(f"{current_server}\t{servers[current_server]['ip']}")
    else:
        print("Error: No server set.")


def traceroute(servers, current_server, target):
    """
    parameters:
    servers- Dictionary where all servers, IPV4, connections are stored
    current-server- The current server that is chosen by the user
    target- the end goal

    returns- the output

    traceroute() works hand in hand with traceroute_helper to search thry the servers dictionary and find the 'ideal' path
    not always the best path. 
    """
   
    target_server = input_helper(servers, target)

    if target_server:
        visited = {}  # starts as emptty dictionary 
        for server in servers:
            visited[server] = False  # All start at false
        path = traceroute_helper(servers, current_server, target_server, visited)

        if path:
            print(f"Tracing route to {target_server} [{servers[target_server]['ip']}]")
            for i in range(len(path)):
                server, time = path[i]
                # Print out the tracert board
                print(f"\t {i}\t{time}\t[{servers[server]['ip']}]    {server}") # Spacing here is annyoing
            print("Trace complete.")
        else:
            print(f"Unable to route to target system name {target}.")
    else:
        print(f"Error: Target {target} not found.")



def traceroute_helper(servers, current_server, target, visited):
    """
    parameters: 
    servers- Dictionary where all servers, IPV4, connections are stored
    current-server- The current server that is chosen by the user
    target- the end goal
    visited- the list of visited 

    return- to the traceroute funciton

    traceroute_helper- helps with the recursive path finding and works hand in hand with traceroute()
    """
    # Base case
    if current_server == target:
        return [(current_server, 0)]  # TA reccomended tuples, as tuples are just immutable lists, prevent unwanted adding to list

    visited[current_server] = True  
    path = []

    for neighbor in servers[current_server]["connections"]:
        if not visited[neighbor]:
            connection_time = servers[current_server]["connections"][neighbor]
            # Now we'll search with recursion
            result_path = traceroute_helper(servers, neighbor, target, visited)
            if result_path: 
                # Add the current server to the path 
                path = [(current_server, connection_time)] + result_path  # TA reccomended tuples, as tuples are just immutable lists, prevent unwanted adding to list
                return path

    visited[current_server] = False  
    return path  



def input_helper(servers, target):
    """
    parameters:
    servers- Dictionary where all servers, IPV4, connections are stored
    target- end goal 

    return- True/False

    input_helper() making sure IP's and server_names are allowed
    """
    # Search thru servers dictionary
    for server_name in servers:
        if server_name == target:
            return server_name
        
        if servers[server_name]["ip"] == target:
            return server_name
    return False


def ping(servers, current_server, target):
    """
    parameters:
    servers- Dictionary where all servers, IPV4, connections are stored
    current-server- The current server that is chosen by the user
    target- end goal 

    return- target not found 

    ping() works hand in hand with the ping_helper() to compute the (add) the time taken from one server or several servers from another
    """
    # Resolve target to server name (if given as IP)
    target_server = input_helper(servers, target)

    if not target_server:
        print(f"Error: Server/IP {target} not found.")
        return

   # Where visited servers/IP's are stored
    visited_lst = []
    time = 0

    # Call the recursive helper function
    time = ping_helper(servers, current_server, target_server, visited_lst, time)

    if time != False:
        # Output
        print(f"Reply from {target_server} [{servers[target_server]['ip']}] time = {time} ms")
    else:
        print("Error: No path to selected server.")



def ping_helper(servers, current_server, ip_name, visited_lst, time):
    """
   parameters:
   servers- Dictionary where all servers, IPV4, connections are stored
   current-server- The current server that is chosen by the user
   ip_name- the IP name 
   visted_lst = list of visited servers
   time- time taken from one sever to another 

   return: total_time, True/False

   ping_helper() works hand in hand with the ping() to compute the (add) the time taken from one server or several servers from another
    """
    # Base case: Reached the target server
    if current_server == ip_name:
        return time  # Return the calculated time when the destination is found.

    # Avoid revisiting the same server
    if current_server in visited_lst:
        return False

    visited_lst.append(current_server)

    # Now we'll just going through the dictionary, somewhat similar to the spiderwebbing.py 
    for neighbor in servers[current_server]["connections"]:
        if neighbor not in visited_lst:
            connect_time = servers[current_server]["connections"][neighbor]
            total_time = ping_helper(servers, neighbor, ip_name, visited_lst, time + connect_time)
            if total_time != False:
                return total_time  # time added ups 

    return False


def user_command_input(servers, current_server):
    """
    parameters: 
    servers- Dictionary where all servers, IPV4, connections are stored
    current_server- the current server that is chosen by the user

    return- current_server 

    user_command_input() will take input from the user then split on the empty space and send the correct input to its respective function 
    """
    # The only input taken 
    user_command = input('>>> ').lower()

    # Split on the white empty space
    user_command_split = user_command.split(' ')

   # Check the user_input_split at a specfic index for the respective call. Then sends correct infomation to its respective function
    if user_command_split[0] == 'create-server':
        create_server(servers, user_command_split[1], user_command_split[2])
    elif user_command_split[0] == 'create-connection':
        create_connection(servers, user_command_split[1], user_command_split[2], int(user_command_split[3]))  # 3rd is the input for time hence cast as an int
    elif user_command_split[0] == 'set-server':
        current_server = set_server(servers, user_command_split[1], current_server)
    elif user_command_split[0] in ['traceroute', 'tracert']:
        traceroute(servers, current_server, user_command_split[1])
    elif user_command_split[0] == 'display-servers':
        display_servers(servers)
    elif user_command_split[0] == 'ip-config':
        ip_config(servers, current_server)
    elif user_command_split[0] == 'ping':
        ping(servers, current_server, user_command_split[1])
    elif user_command_split[0] == 'help':
        display_commands()
    elif user_command_split[0] in ['dictionary', 'd']:
        print_dictionary(servers)
    elif user_command_split[0] in ['quit', 'exit', 'logout', 'clear']:  # 'clear' so its faster to work with in terminal
        print('Logout Successful')
        return True  # IF return true THEN game should end 
    else:
        print('ERROR: Command not found, type help for available commands')

    return current_server  


def run_the_internet():
    """
   parameters: None
   return: none 

   run_the_internet() will call the user_command_input then the simulation of the internet is run
    """
    # Servers dictionary is where all servers, IPV4's, connections will be stored
    servers = {}
    current_server = False
    game_over = False


    # End game with true/false flag
    while not game_over:  
        current_server = user_command_input(servers, current_server)
        
        if current_server == True: 
            game_over = True


if __name__ == '__main__':
    run_the_internet()
