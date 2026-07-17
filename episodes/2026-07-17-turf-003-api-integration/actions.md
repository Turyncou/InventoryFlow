# Actions

- Added product initialization and inventory snapshot mapping in `frontend/src/App.tsx`.
- Added typed product/order response contracts in `frontend/src/api/inventoryflow.ts`.
- Changed frontend order status handling from fake `PENDING_PAYMENT` data to backend `CREATED`.
- Updated `frontend/src/App.test.tsx` to verify initialization against mocked API responses.
- Reproduced and verified the complete HTTP workflow through `http://localhost:5173/api`.
