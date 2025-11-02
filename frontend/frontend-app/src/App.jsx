import { Routes, Route } from 'react-router-dom';

/*import Home from "./pages/Home";
import SelectLLM from './pages/ChatInterface';*/
import INputPDF from './pages/InputPDF';

function App() {
  return (
    <div className="min-h-screen overflow-x-hidden overflow-y-auto">
      <Routes>
        {/*<Route path="/" element={<Home />} />
        <Route path="/:id" element={<Home />} /> {/* ID là collection_name 
        <Route path="/:de" element={<SelectLLM />} />*/}
        <Route path="/" element={<INputPDF />} />
      </Routes>
    </div>
  );
}

export default App;
