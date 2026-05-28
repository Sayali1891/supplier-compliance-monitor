import React, { useEffect, useState } from "react";
import axios from "axios";

function App() {

  const [suppliers, setSuppliers] = useState([]);

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/suppliers/")
      .then((response) => {
        setSuppliers(response.data);
      })
      .catch((error) => {
        console.log(error);
      });
  }, []);

  return (
    <div
      style={{
        padding: "40px",
        backgroundColor: "#f4f4f4",
        minHeight: "100vh",
        fontFamily: "Arial",
      }}
    >
      <h1>Supplier Compliance Dashboard 🚀</h1>

      {suppliers.length === 0 ? (
        <p>No Suppliers Found</p>
      ) : (
        suppliers.map((supplier) => (
          <div
            key={supplier.id}
            style={{
              background: "white",
              padding: "20px",
              marginTop: "20px",
              borderRadius: "10px",
              boxShadow: "0 2px 8px rgba(0,0,0,0.1)",
            }}
          >
            <h2>{supplier.name}</h2>

            <p>
              <strong>Region:</strong>{" "}
              {supplier.region}
            </p>

            <p>
              <strong>Compliance:</strong>{" "}
              {supplier.compliance_status}
            </p>

            <p>
              <strong>Risk:</strong>{" "}
              {supplier.risk_level}
            </p>
          </div>
        ))
      )}
    </div>
  );
}

export default App;