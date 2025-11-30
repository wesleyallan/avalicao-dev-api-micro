from datetime import datetime
from typing import List, Optional
from models import ClientResponse, ClientRequest


class QueueService:
    
    def __init__(self):
        self._queue: List[dict] = []
        self._id_counter = 1
    
    def add_client(self, client: ClientRequest) -> ClientResponse:
        new_client = {
            'id': self._id_counter,
            'name': client.name,
            'service_type': client.service_type,
            'arrival_date': datetime.now(),
            'served': False
        }
        
        if client.service_type == 'P':
            insert_position = len(self._queue)
            for i, c in enumerate(self._queue):
                if c['service_type'] == 'N' and not c['served']:
                    insert_position = i
                    break
            self._queue.insert(insert_position, new_client)
        else:
            self._queue.append(new_client)
        
        self._id_counter += 1
        self._update_positions()
        
        position = self._find_position_by_id(new_client['id'])
        
        return ClientResponse(
            id=new_client['id'],
            position=position,
            name=new_client['name'],
            arrival_date=new_client['arrival_date'],
            served=new_client['served'],
            service_type=new_client['service_type']
        )
    
    def list_queue(self) -> List[ClientResponse]:
        unserved_clients = [
            c for c in self._queue if not c['served']
        ]
        
        return [
            ClientResponse(
                id=c['id'],
                position=self._find_position_by_id(c['id']),
                name=c['name'],
                arrival_date=c['arrival_date'],
                served=c['served'],
                service_type=c['service_type']
            )
            for c in unserved_clients
        ]
    
    def get_client_by_id(self, client_id: int) -> Optional[ClientResponse]:
        client = None
        for c in self._queue:
            if c['id'] == client_id:
                client = c
                break
        
        if client is None or client['served']:
            return None
        
        position = self._find_position_by_id(client_id)
        
        return ClientResponse(
            id=client['id'],
            position=position,
            name=client['name'],
            arrival_date=client['arrival_date'],
            served=client['served'],
            service_type=client['service_type']
        )
    
    def get_client_by_position(self, position: int) -> Optional[ClientResponse]:
        unserved_clients = [
            c for c in self._queue if not c['served']
        ]
        
        if position < 1 or position > len(unserved_clients):
            return None
        
        client = unserved_clients[position - 1]
        position_calculated = self._find_position_by_id(client['id'])
        
        return ClientResponse(
            id=client['id'],
            position=position_calculated,
            name=client['name'],
            arrival_date=client['arrival_date'],
            served=client['served'],
            service_type=client['service_type']
        )
    
    def call_next(self) -> None:
        unserved_clients = [
            c for c in self._queue if not c['served']
        ]
        
        if len(unserved_clients) > 0:
            first_client = unserved_clients[0]
            first_client['served'] = True
        
    def remove_client_by_id(self, client_id: int) -> bool:
        client_to_remove = None
        for c in self._queue:
            if c['id'] == client_id and not c['served']:
                client_to_remove = c
                break
        
        if client_to_remove is None:
            return False
        
        self._queue.remove(client_to_remove)
        return True
    
    def remove_client(self, position: int) -> bool:
        unserved_clients = [
            c for c in self._queue if not c['served']
        ]
        
        if position < 1 or position > len(unserved_clients):
            return False
        
        client_to_remove = unserved_clients[position - 1]
        self._queue.remove(client_to_remove)
        
        return True
    
    def _find_position_by_id(self, client_id: int) -> int:
        unserved_clients = [
            c for c in self._queue if not c['served']
        ]
        
        for i, client in enumerate(unserved_clients, start=1):
            if client['id'] == client_id:
                return i
        
        return 0
    
    def _update_positions(self):
        pass


queue_service = QueueService()
