from diagrams import Cluster, Diagram, Edge
from diagrams.aws.compute import EC2
from diagrams.aws.storage import S3
from diagrams.aws.network import Nacl
from diagrams.aws.network import InternetGateway
from diagrams.aws.network import PublicSubnet, PrivateSubnet
from diagrams.aws.network import VPC
from diagrams.aws.network import RouteTable
from diagrams.custom import Custom

graph_attr = {
    "splines": "ortho",
    "ranksep": "0.8",
    "nodesep": "0.5",
    "fontsize": "14",
    "bgcolor": "white",
    "pad": "0.5"
}

with Diagram("Arquitetura SolarWay", 
             show=False, 
             graph_attr=graph_attr,
             direction="LR"):
    
    internet = Custom("Internet", "./internet.png")
    
    with Cluster("AWS Cloud"):
        s3 = S3("Arquivos S3")
        
        with Cluster("Região us-east-1"):
            
            with Cluster("VPC SolarWay\n10.0.0.0/26 - 4 Hosts"):
                
                igw = InternetGateway("Internet Gateway")
                rt_public = RouteTable("Route Table\nPública")
                nginx = Custom("Nginx\nLoad Balancer", "./nginx-icon.png")
                acl_back = Nacl("NACL\nBack-end")   
                acl_front = Nacl("NACL\nFront-end")
                acl_chatbot = Nacl("NACL\nChatbot")
                acl_db = Nacl("NACL\nDatabase")
                        
                with Cluster("Sub-rede Privada A\n10.0.0.0/29 - 8 Hosts"):
                            ec_front = [EC2("Front-end 1"), EC2("Front-end 2")]
                            
                with Cluster("Sub-rede Privada B\n10.0.0.0/29 - 8 Hosts"):
                            ec_back = [EC2("Back-end 1"), EC2("Back-end 2")]
                    
                with Cluster("Sub-rede Privada Chatbot\n10.0.3.0/28 - 16 Hosts"):
                    ec_web = EC2("Webscraping")
                    ec_chatbot = EC2("Chatbot\nWhatsApp")
                    
                with Cluster("Sub-rede Privada Banco\n10.0.2.0/28 - 16 Hosts"):
                    ec_db = EC2("Banco de Dados")
   
    internet >> Edge(label="HTTPS", color="green") >> igw
    igw >> Edge(color="green") >> s3
    igw - Edge(color="green") - rt_public
    
    
    rt_public - Edge(color="green") - nginx
    
    nginx - Edge(color="orange") - [acl_back, acl_front]
    acl_front - Edge(color="orange") - ec_front
    acl_back - Edge(color="orange") - ec_back
    
    rt_public - Edge(color="red") - [acl_chatbot, acl_back, acl_front]
    acl_chatbot - Edge(color="red") - Edge(color="red") - ec_chatbot
    
    
    ec_web >> Edge(color="blue") >> acl_chatbot >> Edge(color="blue") >> rt_public
    rt_public >> Edge(color="blue") >> acl_db >> Edge(color="blue") >> ec_db
    