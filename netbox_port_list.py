from extras.scripts import *
from django.utils.text import slugify

from dcim.choices import DeviceStatusChoices, SiteStatusChoices
from dcim.models import Device, Site, Region, DeviceType, Interface, FrontPort
from extras.models import Tag
from ipam.models import Prefix, VLAN
from jinja2 import Environment, FileSystemLoader
from pathlib import Path
import json, yaml
import pytz
import subprocess
# def select( devices):
        
#         for device in devices:
#             return str(device.device_type)

class PortSelect(Script):
    
    class Meta:
        name = "List device ports"
        description = "Listing physical ports for inventory devices"
        commit_default = False

    switch= ObjectVar(
        required=False,
        model=Device,
        query_params={"status" : "inventory", "role_id": 2},
        description="Firewalls from Inventory"
    )
    
               
    ports = MultiObjectVar(
        required = False,
        model=Interface,
        query_params={'device_id' : '$switch' },
        description=f"Device Type ports "
    )
    

    def run(self, data, commit=False):
        
        #self.log_info(f"{type(data['firewall'].device_type)}, {data['firewall']}")
        self.log_info(f"{data['switch']},   {data['switch'].device_type}")

