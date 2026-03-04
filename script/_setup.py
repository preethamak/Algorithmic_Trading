from boa.contracts.abi.abi_contract import ABIContract
from typing import Tuple
from moccasin.config import get_active_network
import boa

STARTING_ETH_BAL = int(1000e18) #1000ETH
STARTING_WETH_BAL = int(1e18)
STARTING_USDC_BAL = int(100e6)

def _add_eth_balance():
    boa.env.set_balance(boa.env.eoa, STARTING_ETH_BAL)
    

def _add_token_balance(usdc, weth, active_network):
    print(f'Starting balance of WETH {weth.balanceOf(boa.env.eoa)}')
    weth.deposit(value=STARTING_WETH_BAL)
    print(f'Ending WETH balance {weth.balanceOf(boa.env.eoa)}')
    
    our_address = boa.env.eoa
    print(f'USDC balance before mint: {usdc.balanceOf(our_address)}')
    with boa.env.prank(usdc.owner()):
        usdc.updateMasterMinter(our_address)
        
    usdc.configureMinter(our_address, STARTING_USDC_BAL)
    usdc.mint(our_address, STARTING_USDC_BAL)
    print(f'USDC balance after mint: {usdc.balanceOf(our_address)}')

def setup_script() -> Tuple[ABIContract, ABIContract, ABIContract, ABIContract]:
    print("Starting setup script....")
    
    # 1. Give WETH
    # 2. Give USDC
    active_network = get_active_network()
    
    usdc = active_network.manifest_named("usdc")
    weth = active_network.manifest_named("weth")
    
    if active_network.is_local_or_forked_network():
        _add_eth_balance()
        _add_token_balance(usdc, weth, active_network)
        


def moccasin_main():
    setup_script()