import React, { useState, useEffect } from "react";
import axios from "axios";
import Navbar from "./components/Navbar";
import BacklinkForm from "./components/BacklinkForm";
import BacklinkTable from "./components/BacklinkTable";

function App() {
  const [backlinks, setBacklinks] = useState([]);
  const [editing, setEditing] = useState(false);
  const [currentIndex, setCurrentIndex] = useState(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [currentPage, setCurrentPage] = useState(1);
  const backlinksPerPage = 5;

  const API_URL = "http://127.0.0.1:5000/api/backlinks";

  // Fetch all backlinks from backend
  useEffect(() => {
    axios.get(API_URL).then((res) => setBacklinks(res.data));
  }, []);

  // Add backlink
  const addBacklink = async (newBacklink) => {
    const res = await axios.post(API_URL, newBacklink);
    setBacklinks([res.data.backlink, ...backlinks]);
  };

  // Delete backlink
  const deleteBacklink = async (id) => {
    await axios.delete(`${API_URL}/${id}`);
    setBacklinks(backlinks.filter((b) => b.id !== id));
    setEditing(false);
  };

  // Start editing backlink
  const startEdit = (index) => {
    setEditing(true);
    setCurrentIndex(index);
  };

  // Update backlink
  const updateBacklink = async (updatedBacklink) => {
    const id = backlinks[currentIndex].id;
    const res = await axios.put(`${API_URL}/${id}`, updatedBacklink);
    const updated = backlinks.map((b, i) =>
      i === currentIndex ? res.data.backlink : b
    );
    setBacklinks(updated);
    setEditing(false);
    setCurrentIndex(null);
  };

  // Search + Pagination
  const filteredBacklinks = backlinks.filter((b) =>
    Object.values(b).join(" ").toLowerCase().includes(searchTerm.toLowerCase())
  );

  const indexOfLast = currentPage * backlinksPerPage;
  const indexOfFirst = indexOfLast - backlinksPerPage;
  const currentBacklinks = filteredBacklinks.slice(indexOfFirst, indexOfLast);
  const totalPages = Math.ceil(filteredBacklinks.length / backlinksPerPage);
  const paginate = (pageNumber) => setCurrentPage(pageNumber);

  return (
    <div>
      <Navbar />
      <div className="container">
        <BacklinkForm
          onAdd={addBacklink}
          onUpdate={updateBacklink}
          editing={editing}
          currentBacklink={editing ? backlinks[currentIndex] : null}
        />

        <div className="mb-3">
          <input
            type="text"
            className="form-control"
            placeholder="Search by Project, Website, URL..."
            value={searchTerm}
            onChange={(e) => {
              setSearchTerm(e.target.value);
              setCurrentPage(1);
            }}
          />
        </div>

        <BacklinkTable
          backlinks={currentBacklinks}
          onDelete={(index) => deleteBacklink(backlinks[index].id)}
          onEdit={startEdit}
        />

        {totalPages > 1 && (
          <nav>
            <ul className="pagination justify-content-center">
              <li
                className={`page-item ${currentPage === 1 ? "disabled" : ""}`}
              >
                <button
                  className="page-link"
                  onClick={() => paginate(currentPage - 1)}
                >
                  Previous
                </button>
              </li>
              {Array.from({ length: totalPages }, (_, i) => (
                <li
                  key={i}
                  className={`page-item ${
                    currentPage === i + 1 ? "active" : ""
                  }`}
                >
                  <button className="page-link" onClick={() => paginate(i + 1)}>
                    {i + 1}
                  </button>
                </li>
              ))}
              <li
                className={`page-item ${
                  currentPage === totalPages ? "disabled" : ""
                }`}
              >
                <button
                  className="page-link"
                  onClick={() => paginate(currentPage + 1)}
                >
                  Next
                </button>
              </li>
            </ul>
          </nav>
        )}
      </div>
    </div>
  );
}

export default App;
