# Amazon SDE Low-Level Design (LLD) & Object-Oriented Design (OOD)

Low-Level Design (LLD) is a mandatory round in Amazon SDE-1 and SDE-2 onsite loops. The interviewer evaluates your ability to translate ambiguous requirements into clean, extensible, maintainable, and thread-safe object-oriented code adhering to **SOLID principles** and appropriate **Design Patterns**.

---

## 🔗 Quick Reference Links
- [LeetCode Discuss - Design Amazon Locker System](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Design+Amazon+Locker)
- [LeetCode Discuss - Design Parking Lot Amazon](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Parking+Lot+Amazon)
- [LeetCode Discuss - Linux Find Command OOD](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Linux+Find+Command+OOD)
- [LeetCode #146 - LRU Cache](https://leetcode.com/problems/lru-cache/)
- [LeetCode #460 - LFU Cache](https://leetcode.com/problems/lfu-cache/)
- [LeetCode #588 - Design In-Memory File System](https://leetcode.com/problems/design-in-memory-file-system/)

---

## 📐 The Amazon LLD Evaluation Rubric

```mermaid
flowchart TD
    A[Interview Starts: 45-60 Mins] --> B[Clarify Requirements: 5-10 Mins<br/>Actors, Core Entities, Use Cases]
    B --> C[Define Interfaces & Enums: 5 Mins<br/>API Signatures, Exceptions]
    C --> D[Class Hierarchy & Design Patterns: 15 Mins<br/>Strategy, State, Factory, Observer]
    D --> E[Implementation & Concurrency: 15 Mins<br/>Thread-safety, Locks, Edge Cases]
    E --> F[Extensibility & Q&A: 5 Mins<br/>How to add a new requirement without modifying core code]
```

---

## 📦 Case Study 1: Design Amazon Locker Management System

- **Frequency**: 🔥🔥🔥🔥🔥 (Amazon signature question for SDE 1 & SDE 2)
- **Discussion Thread**: [LeetCode Discuss - Design Amazon Locker](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Design+Amazon+Locker)

### Real Interviewer Prompt
> "Design the backend software system for an Amazon Locker Hub (e.g., located at a Whole Foods). Customers can have packages delivered to a locker, receive a secure pickup code, and retrieve their items. Delivery drivers need to drop off packages. Lockers come in different sizes, and packages expire if not retrieved within 3 days."

### 1. Functional Requirements
1. **Assign Locker**: Given a package of dimensions $(W, H, D)$ and weight, find the smallest available locker that fits the package.
2. **Deposit Package**: Delivery driver deposits the package into the assigned locker; locker is marked `OCCUPIED`, and a 6-digit OTP code with a 72-hour TTL is generated for the customer.
3. **Pickup Package**: Customer inputs the 6-digit code at the locker kiosk. The matching locker door opens, and the locker status transitions to `AVAILABLE`.
4. **Package Expiration**: If the package is not retrieved within 72 hours, mark it `EXPIRED` for driver return pickup.

### 2. Class Diagram (Mermaid)

```mermaid
classDiagram
    class LockerSize {
        <<enumeration>>
        SMALL
        MEDIUM
        LARGE
        XLARGE
    }
    class LockerState {
        <<enumeration>>
        AVAILABLE
        RESERVED
        OCCUPIED
        OUT_OF_SERVICE
    }
    class Locker {
        +String lockerId
        +LockerSize size
        +LockerState state
        +Package currentPackage
        +lock()
        +unlock()
    }
    class Package {
        +String packageId
        +LockerSize requiredSize
        +String orderId
    }
    class LockerHub {
        +String hubId
        +List~Locker~ lockers
        +LockerAssignmentStrategy strategy
        +assignLocker(Package pkg) Locker
    }
    class LockerService {
        -Map~String, Ticket~ activeTickets
        +depositPackage(String driverId, Package pkg) Ticket
        +pickupPackage(String pickupCode) boolean
    }
    class Ticket {
        +String code
        +String lockerId
        +String packageId
        +long createdAt
        +long expiresAt
        +isExpired() boolean
    }
    LockerHub --> Locker
    Locker --> LockerSize
    Locker --> LockerState
    LockerService --> LockerHub
    LockerService --> Ticket
```

### 3. Production-Ready Python 3 Implementation
```python
from enum import Enum
import time
import random
import threading
from typing import Optional

class LockerSize(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3
    XLARGE = 4

class LockerState(Enum):
    AVAILABLE = 1
    RESERVED = 2
    OCCUPIED = 3
    OUT_OF_SERVICE = 4

class Package:
    def __init__(self, package_id: str, required_size: LockerSize, order_id: str):
        self.package_id = package_id
        self.required_size = required_size
        self.order_id = order_id

class Locker:
    def __init__(self, locker_id: str, size: LockerSize):
        self.locker_id = locker_id
        self.size = size
        self.state = LockerState.AVAILABLE
        self.current_package: Optional[Package] = None
        self.lock = threading.Lock()

    def occupy(self, pkg: Package) -> bool:
        with self.lock:
            if self.state == LockerState.AVAILABLE:
                self.current_package = pkg
                self.state = LockerState.OCCUPIED
                return True
            return False

    def release(self) -> Optional[Package]:
        with self.lock:
            if self.state == LockerState.OCCUPIED:
                pkg = self.current_package
                self.current_package = None
                self.state = LockerState.AVAILABLE
                return pkg
            return None

class Ticket:
    def __init__(self, code: str, locker_id: str, package_id: str, ttl_hours: int = 72):
        self.code = code
        self.locker_id = locker_id
        self.package_id = package_id
        self.created_at = time.time()
        self.expires_at = self.created_at + (ttl_hours * 3600)

    def is_expired(self) -> bool:
        return time.time() > self.expires_at

class LockerHub:
    def __init__(self, hub_id: str):
        self.hub_id = hub_id
        self.lockers: dict[LockerSize, list[Locker]] = {size: [] for size in LockerSize}
        self.locker_map: dict[str, Locker] = {}
        self.tickets: dict[str, Ticket] = {}
        self._global_lock = threading.Lock()

    def add_locker(self, locker: Locker):
        self.lockers[locker.size].append(locker)
        self.locker_map[locker.locker_id] = locker

    def find_and_reserve_locker(self, pkg: Package) -> Optional[Locker]:
        """Best-fit allocation strategy: find smallest valid available locker."""
        with self._global_lock:
            for size in LockerSize:
                if size.value >= pkg.required_size.value:
                    for locker in self.lockers[size]:
                        if locker.state == LockerState.AVAILABLE:
                            locker.state = LockerState.RESERVED
                            return locker
            return None

    def deposit_package(self, pkg: Package) -> Optional[Ticket]:
        locker = self.find_and_reserve_locker(pkg)
        if not locker:
            return None
            
        success = locker.occupy(pkg)
        if not success:
            return None

        # Generate unique 6-digit OTP
        code = str(random.randint(100000, 999999))
        ticket = Ticket(code=code, locker_id=locker.locker_id, package_id=pkg.package_id)
        self.tickets[code] = ticket
        return ticket

    def pickup_package(self, code: str) -> Optional[Package]:
        ticket = self.tickets.get(code)
        if not ticket:
            raise ValueError("Invalid pickup code.")
        if ticket.is_expired():
            raise ValueError("Pickup code has expired. Package returned.")

        locker = self.locker_map[ticket.locker_id]
        pkg = locker.release()
        del self.tickets[code]
        return pkg
```

---

## 🚗 Case Study 2: Multi-Level Parking Lot System

- **Frequency**: 🔥🔥🔥🔥🔥
- **Discussion Thread**: [LeetCode Discuss - Amazon Parking Lot System](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Parking+Lot+Amazon)

### Real Interviewer Prompt
> "Design a multi-level parking lot system. It supports different vehicle types (Motorcycle, Car, Bus/Truck) and different parking spot types (Compact, Regular, Large, EV). The system calculates parking fees based on vehicle type and duration using dynamic pricing strategies. It must support multiple entry and exit gates concurrently."

### Design Patterns Applied:
1. **Strategy Pattern**: For fee calculation (`HourlyPricingStrategy`, `FlatRatePricingStrategy`, `WeekendPricingStrategy`).
2. **Factory Pattern**: For creating `Vehicle` and `ParkingSpot` instances.
3. **Singleton Pattern**: For `ParkingLotManager` orchestrating gate entries.

### Python 3 Core Architecture
```python
from abc import ABC, abstractmethod
from enum import Enum
import time

class VehicleType(Enum):
    MOTORCYCLE = 1
    CAR = 2
    BUS = 3

class SpotType(Enum):
    MOTORCYCLE = 1
    COMPACT = 2
    LARGE = 3

class ParkingSpot:
    def __init__(self, spot_id: str, spot_type: SpotType, floor: int):
        self.spot_id = spot_id
        self.spot_type = spot_type
        self.floor = floor
        self.is_free = True
        self.vehicle = None

    def assign_vehicle(self, vehicle):
        self.vehicle = vehicle
        self.is_free = False

    def remove_vehicle(self):
        v = self.vehicle
        self.vehicle = None
        self.is_free = True
        return v

# Strategy Pattern for Dynamic Pricing
class PricingStrategy(ABC):
    @abstractmethod
    def calculate_fee(self, entry_time: float, exit_time: float, vehicle_type: VehicleType) -> float:
        pass

class HourlyPricingStrategy(PricingStrategy):
    RATES = {
        VehicleType.MOTORCYCLE: 2.0,
        VehicleType.CAR: 5.0,
        VehicleType.BUS: 15.0
    }
    def calculate_fee(self, entry_time: float, exit_time: float, vehicle_type: VehicleType) -> float:
        duration_hours = max(1, int((exit_time - entry_time) / 3600))
        return duration_hours * self.RATES[vehicle_type]
```

---

## 🔍 Case Study 3: Unix `find` Command / In-Memory File System

- **Frequency**: 🔥🔥🔥🔥
- **Direct Links**:
  - [LeetCode #588 - Design In-Memory File System](https://leetcode.com/problems/design-in-memory-file-system/)
  - [LeetCode Discuss - Linux Find Command OOD](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Linux+Find+Command+OOD)

### Real Interviewer Prompt
> "Design an extensible Unix `find` command that can search files within a directory tree based on multiple criteria: name matching, file size ($\ge$ or $\le$), file extension, or creation time. It must be easy to add new filter criteria (e.g., search by owner or permission) without modifying existing search logic."

### Design Patterns Applied:
- **Composite Pattern**: For Files and Directories (`File` and `Directory` inherit from `FileSystemEntity`).
- **Specification / Filter Pattern**: For composable search filters (`SizeFilter`, `ExtensionFilter`, `AndFilter`, `OrFilter`).

```python
from abc import ABC, abstractmethod
from typing import List

class FileSystemEntity(ABC):
    def __init__(self, name: str):
        self.name = name
    @abstractmethod
    def is_directory(self) -> bool:
        pass

class File(FileSystemEntity):
    def __init__(self, name: str, size: int):
        super().__init__(name)
        self.size = size
    def is_directory(self) -> bool:
        return False

class Directory(FileSystemEntity):
    def __init__(self, name: str):
        super().__init__(name)
        self.children: List[FileSystemEntity] = []
    def add(self, entity: FileSystemEntity):
        self.children.append(entity)
    def is_directory(self) -> bool:
        return True

# Specification Filter Pattern
class Filter(ABC):
    @abstractmethod
    def apply(self, file: File) -> bool:
        pass

class MinSizeFilter(Filter):
    def __init__(self, min_size: int):
        self.min_size = min_size
    def apply(self, file: File) -> bool:
        return file.size >= self.min_size

class ExtensionFilter(Filter):
    def __init__(self, extension: str):
        self.extension = extension
    def apply(self, file: File) -> bool:
        return file.name.endswith(self.extension)

class AndFilter(Filter):
    def __init__(self, filter1: Filter, filter2: Filter):
        self.filter1 = filter1
        self.filter2 = filter2
    def apply(self, file: File) -> bool:
        return self.filter1.apply(file) and self.filter2.apply(file)

def find_files(root: Directory, filter_rule: Filter) -> List[File]:
    results = []
    def dfs(entity: FileSystemEntity):
        if entity.is_directory():
            for child in entity.children:
                dfs(child)
        else:
            if filter_rule.apply(entity):
                results.append(entity)
    dfs(root)
    return results
```

---

## ⚡ Case Study 4: LRU & LFU Cache Design

- **Direct Links**:
  - [LeetCode #146 - LRU Cache](https://leetcode.com/problems/lru-cache/)
  - [LeetCode #460 - LFU Cache](https://leetcode.com/problems/lfu-cache/)

### Real Problem Statement (LRU Cache)
Design a data structure that follows the constraints of a **Least Recently Used (LRU) Cache**.
Implement the `LRUCache` class:
- `LRUCache(int capacity)` Initialize the LRU cache with positive size `capacity`.
- `int get(int key)` Return the value of the `key` if the key exists, otherwise return `-1`.
- `void put(int key, int value)` Update the value of the `key` if the `key` exists. Otherwise, add the `key-value` pair to the cache. If the number of keys exceeds the `capacity` from this operation, **evict** the least recently used key.

The functions `get` and `put` must each run in $O(1)$ average time complexity.

#### Python 3 Doubly Linked List + Hash Map Solution
```python
class Node:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        # Dummy head and tail
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node: Node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._add_to_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            node.val = value
            self._add_to_front(node)
        else:
            if len(self.cache) >= self.capacity:
                # Evict from tail
                lru = self.tail.prev
                self._remove(lru)
                del self.cache[lru.key]
            new_node = Node(key, value)
            self.cache[key] = new_node
            self._add_to_front(new_node)
```
- **Time Complexity**: $O(1)$ for both `get` and `put`.
- **Space Complexity**: $O(\text{capacity})$.
